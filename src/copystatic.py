import os
import shutil


def copy_directory_recursive(src, dst):
    """
    Recursively copies all files and directories from the source path (src)
    to the destination path (dst).
    """
    # # Base Case / Directory Initialization:
    # # If the destination directory does not exist, create it.
    if not os.path.exists(dst):
        os.mkdir(dst)

    # # Read the contents of the source directory.
    # # os.listdir returns a list of names of the entries in the directory.
    for item in os.listdir(src):
        # # Construct the absolute/relative paths for both source and destination.
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)

        # # Conditional Processing (Traversing Branch):
        # # Check if the current item is a file or a subdirectory.
        if os.path.isfile(src_path):
            # # If it is a file, copy the file data and permissions.
            # # Log the file copy path mapping to stdout for visibility.
            print(f"Copying file: {src_path} -> {dst_path}")
            shutil.copy(src_path, dst_path)
        else:
            # # If it is a directory, recursively call this function.
            # # This is the recursive step: we enter the subdirectory and repeat.
            print(f"Entering directory: {src_path} -> {dst_path}")
            copy_directory_recursive(src_path, dst_path)
