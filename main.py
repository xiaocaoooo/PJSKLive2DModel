import asyncio
import json
import os
import shutil
from typing import Any, Dict, List
import aiohttp
from tqdm import tqdm


async def download(
    url: str,
    path: str = "",
    *,
    log_level: str = "1",
    toFile: bool = True,
    toJSON: bool = False,
) -> Any | None:
    assert path == "" or toFile, "path不能为空"
    path = os.path.abspath(path)
    if log_level == "2":
        print(f"正在下载 {url}")
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            data = await resp.read()
    if toFile:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    if log_level == "2":
        print(f"已下载 {path}")
    if toJSON:
        return json.loads(data)
    return None


async def download_model(model: Dict[str, Any], log_level: str):
    tasks = []
    model3_json: Dict[str, Any] = await download(f"https://storage.sekai.best/sekai-live2d-assets/live2d/model/{model['modelPath']}/{model['modelFile']}", f"model/{model['modelBase']}/{model['modelName']}/{model['modelFile']}", log_level=log_level, toJSON=True)  # type: ignore

    tasks.append(
        download(
            f"https://storage.sekai.best/sekai-live2d-assets/live2d/model/{model['modelPath']}/{model3_json['FileReferences']['Moc']}",
            f"model/{model['modelBase']}/{model['modelName']}/{model3_json['FileReferences']['Moc']}",
            log_level=log_level,
        )
    )

    for texture in model3_json["FileReferences"]["Textures"]:
        tasks.append(
            download(
                f"https://storage.sekai.best/sekai-live2d-assets/live2d/model/{model['modelPath']}/{texture}",
                f"model/{model['modelBase']}/{model['modelName']}/{texture}",
                log_level=log_level,
            )
        )

    tasks.append(
        download(
            f"https://storage.sekai.best/sekai-live2d-assets/live2d/model/{model['modelPath']}/{model3_json['FileReferences']['Physics']}",
            f"model/{model['modelBase']}/{model['modelName']}/{model3_json['FileReferences']['Physics']}",
            log_level=log_level,
        )
    )

    motion_base_url = f"https://storage.sekai.best/sekai-live2d-assets/live2d/motion/{'/'.join(model['modelPath'].split('/')[:-1])}/{model['modelPath'].split('/')[-2].replace('_', '')}_motion_base/"
    BuildMotionData: Dict[str, List[str]] = await download(f"{motion_base_url}BuildMotionData.json", log_level=log_level, toFile=False, toJSON=True)  # type: ignore
    types = {"expressions": "facial", "motions": "motion"}
    for typ, motions in BuildMotionData.items():
        for motion in motions:
            tasks.append(
                download(
                    f"{motion_base_url}{types[typ]}/{motion}.motion3.json",
                    f"model/{model['modelBase']}/{model['modelName']}/motions/{motion}.motion3.json",
                    log_level=log_level,
                )
            )
    await asyncio.gather(*tasks)


async def main():
    if os.path.exists("error.log"):
        os.remove("error.log")

    async with aiohttp.ClientSession() as session:
        async with session.get(
            "https://storage.sekai.best/sekai-live2d-assets/live2d/model_list.json"
        ) as resp:
            data = await resp.json()
    # data = [i for i in data if i["modelPath"].startswith("v1")]
    print(f"获取到 {len(data)} 个模型")
    print(
        "请输入想要下载的角色名称, 例如mizuki或ena, 如果需要全部下载输入all (默认: all): ",
        end="",
    )
    name = input().strip().lower()
    if name == "":
        name = "all"
    if name == "all":
        models = data
    else:
        models = [
            item
            for item in data
            if name in item["modelBase"].lower() or name in item["modelName"].lower()
        ]
    print(f"获取到 {len(models)} 个模型")
    print("是否要查看模型信息? (y/n) ", end="")
    if input().lower() == "y":
        for model in models:
            print(f"{model['modelBase']}/{model['modelName']}")
    print("确认下载吗? (y/n) ", end="")
    if input().lower() != "y":
        print("已取消")
        return
    log_level = "1"
    while log_level not in ["1", "2"]:
        if log_level is not None:
            print("输入内容不正确, 请输入1或0")
        print("请选择日志等级")
        print("1. 普通 (默认)")
        print("2. 详细")
        log_level = input("> ").strip()
        if log_level == "":
            log_level = "1"
    print("开始下载")
    # tasks=[]
    accept = 0
    error = 0
    progress = tqdm(models, desc="下载进度")
    for model in progress:
        try:
            progress.set_description(
                f"[成功 {accept} 个, 失败 {error} 个] {model['modelBase']}/{model['modelName']}"
            )
            # print(f"开始下载 {model['modelBase']}/{model['modelName']}")
            await download_model(model, log_level)
            accept += 1
            # print(f"下载完成 {model['modelBase']}/{model['modelName']}")
        except Exception:
            error += 1
            # print(f"下载失败 {model['modelBase']}/{model['modelName']}")

            import traceback

            with open("error.log", "a") as f:
                traceback.print_exc(file=f)

            if os.path.exists(f"model/{model['modelBase']}/{model['modelName']}"):
                shutil.rmtree(f"model/{model['modelBase']}/{model['modelName']}")

            if not os.listdir(f"model/{model['modelBase']}"):
                os.rmdir(f"model/{model['modelBase']}")
        progress.update(1)
        # tasks.append(download_model(model, log_level))
    # await asyncio.gather(*tasks)
    print(f"下载完成, 共 {len(models)} 个模型, 成功 {accept} 个")


if __name__ == "__main__":
    asyncio.run(main())
