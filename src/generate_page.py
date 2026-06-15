import os
from block_markdown import markdown_to_html_node, extract_title


def generate_page(from_path, template_path, dest_path, basepath="/"):
    """
    Reads a markdown file from from_path, converts it to HTML, extracts the title,
    injects them into the template from template_path, and writes the output file
    to dest_path.
    """
    # # Step 1: Log page generation tracking info.
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    # # Step 2: Read raw markdown content from from_path.
    with open(from_path, "r", encoding="utf-8") as f:
        markdown_content = f.read()

    # # Step 3: Read HTML template content from template_path.
    with open(template_path, "r", encoding="utf-8") as f:
        template_content = f.read()

    # # Step 4: Convert Markdown to HTML using block parsing module.
    html_node = markdown_to_html_node(markdown_content)
    html_content = html_node.to_html()

    # # Step 5: Extract page title from Markdown.
    title = extract_title(markdown_content)

    # # Step 6: Inject title and content into HTML template placeholders.
    final_html = template_content.replace("{{ Title }}", title).replace(
        "{{ Content }}", html_content
    )
    final_html = final_html.replace('href="/', f'href="{basepath}')
    final_html = final_html.replace('src="/', f'src="{basepath}')

    # # Step 7: Resolve target build directory path and ensure parent directories exist.
    dest_dir = os.path.dirname(dest_path)
    if dest_dir != "":
        os.makedirs(dest_dir, exist_ok=True)

    # # Step 8: Write finalized HTML document to destination path.
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(final_html)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath="/"):
    """
    Crawls every entry in the content directory (dir_path_content).
    For each markdown file found (.md), compiles it to .html using template_path
    and writes it to dest_dir_path, maintaining the exact directory structure.
    """
    # # Step 1: Read all entries in the current content directory level.
    for entry in os.listdir(dir_path_content):
        # # Construct absolute/relative paths for source and destination.
        src_path = os.path.join(dir_path_content, entry)

        # # Check if the current entry is a file.
        if os.path.isfile(src_path):
            # # Verify the file is a Markdown document before processing.
            if entry.endswith(".md"):
                # # Convert the .md extension to .html for the output filename.
                html_filename = entry.replace(".md", ".html")
                dst_path = os.path.join(dest_dir_path, html_filename)

                # # Compile the Markdown file to the destination HTML path.
                generate_page(src_path, template_path, dst_path, basepath)
        else:
            # # If it is a directory, recursively traverse inside it.
            dst_subdir = os.path.join(dest_dir_path, entry)
            generate_pages_recursive(src_path, template_path, dst_subdir, basepath)

