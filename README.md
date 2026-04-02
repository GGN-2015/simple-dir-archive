# simple-dir-archive
a simple lib for make an archive file for a directory.

## Installation

```bash
pip install simple-dir-archive
```

## Usage

```python
import simple_dir_archive

# load a folder into memory
folder_path = "test_data/test_folder"
data_dict = simple_dir_archive.load_dir_or_file_to_dict(folder_path)

# save the cached folder into new position
output_path = "test_data/copy_folder"
simple_dir_archive.save_dict_to_dir_or_file(data_dict, output_path)

print(
    simple_dir_archive.check_same(
        simple_dir_archive.load_dir_or_file_to_dict(folder_path),
        simple_dir_archive.load_dir_or_file_to_dict(output_path)
    )
)
```
