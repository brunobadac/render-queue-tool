import os
from datetime import datetime

def create_render_structure(project, shot):
    base_path = os.path.join(project, "Renders", shot)

    # Create version folders
    version = 1
    while True:
        version_folder = f"v{version:03}"
        version_path = os.path.join(base_path, version_folder)
        if not os.path.exists(version_path):
            os.makedirs(version_path)
            break
        version += 1

    # Create logs folder
    logs_path = os.path.join(project, "Logs")
    os.makedirs(logs_path, exist_ok=True)

    # Create render filename example
    filename = f"{shot}_v{version:03}_0001.exr"

    # Create log file
    log_file = os.path.join(logs_path, "render_log.txt")
    with open(log_file, "a") as log:
        log.write(f"{datetime.now()} - Render created: {filename}\n")

    print("Render structure created.")
    print(f"Version folder: {version_folder}")
    print(f"Example filename: {filename}")


if __name__ == "__main__":
    project_name = input("Enter project name: ")
    shot_name = input("Enter shot name: ")
    create_render_structure(project_name, shot_name)
