import os
import sys
import shutil
from copystatic import copy_directory_recursive
from generate_page import generate_pages_recursive


def main():
    # # Grab the first CLI argument to the program as the basepath, defaulting to '/'
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    # # Paths definition:
    # # We copy from 'static' directory to target build output 'public' directory.
    src_dir = "static"
    dest_dir = "public"

    # # Cleansing Phase:
    # # Delete the target public directory if it exists to ensure a clean rebuild slate.
    if os.path.exists(dest_dir):
        print(f"Cleaning target directory: {dest_dir}")
        shutil.rmtree(dest_dir)

    # # Copy Phase:
    # # Trigger the recursive traversal function to copy static files to public.
    print(f"Copying static content from {src_dir} to {dest_dir}...")
    copy_directory_recursive(src_dir, dest_dir)
    print("Static sync complete!")

    # # Page Generation Phase:
    # # Compile all Markdown documents under 'content/' recursively into 'public/'.
    generate_pages_recursive("content", "template.html", "public", basepath)
    print("Page generation complete!")


if __name__ == "__main__":
    # # Execute the main program when running the script directly.
    main()