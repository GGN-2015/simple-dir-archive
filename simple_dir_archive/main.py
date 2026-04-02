import os
import base64
import shutil
from typing import Optional

def load_dir_or_file_to_dict(path:str) -> Optional[dict]:
    if os.path.isfile(path):
        with open(path, "rb") as fp_bin:
            content = fp_bin.read()
        return {
            "type": "file",
            "content": base64.b64encode(content).decode("utf-8")
        }
    
    elif os.path.isdir(path):
        ans = {
            "type": "dir",
            "content": dict()
        }
        for sub_filename in os.listdir(path):
            filepath = os.path.join(path, sub_filename)
            file_obj = load_dir_or_file_to_dict(filepath)
            if file_obj is not None:
                ans["content"][sub_filename] = file_obj
        return ans

    else:
        return None

# 检查两个文件是否相同
def check_same(dict_data_1:Optional[dict], dict_data_2:Optional[dict]) -> bool:
    if dict_data_1 is None or dict_data_2 is None:
        return (dict_data_1 is None) and (dict_data_2 is None)
    
    if dict_data_1.get("type") != dict_data_2.get("type"):
        return False
    
    if dict_data_1.get("type") == "file":
        return dict_data_1["content"] == dict_data_2["content"]
    
    elif dict_data_1.get("type") == "dir":
        if len(dict_data_1["content"]) != len(dict_data_2["content"]):
            return False
        
        for sub_name in dict_data_1["content"]:
            if dict_data_2["content"].get(sub_name) is None:
                return False
            
            if not check_same(dict_data_1["content"][sub_name], 
                              dict_data_2["content"][sub_name]):
                return False
        return True
    
    else:
        raise TypeError(f"{dict_data_1.get("type")} is not an available type.")

def save_dict_to_dir_or_file(dict_data:Optional[dict], aimpath:str):
    if dict_data is None:
        return

    aimpath = os.path.abspath(aimpath)
    dirname = os.path.dirname(aimpath)
    os.makedirs(dirname, exist_ok=True)

    if dict_data.get("type") == "file":
        with open(aimpath, "wb") as fp_bin:
            fp_bin.write(
                base64.b64decode(dict_data["content"])
            )

    elif dict_data.get("type") == "dir":
        if os.path.isdir(aimpath): # 删除旧目录
            shutil.rmtree(aimpath)

        os.makedirs(aimpath, exist_ok=True) # 创建目录
        for filename in dict_data["content"]:
            filepath = os.path.join(aimpath, filename)
            save_dict_to_dir_or_file(
                dict_data["content"][filename],
                filepath
            )

    else:
        raise TypeError(
            f"{dict_data.get("type")} is not an available type.")

if __name__ == "__main__":
    data_dict = load_dir_or_file_to_dict(".")
    save_dict_to_dir_or_file(data_dict, "test")
