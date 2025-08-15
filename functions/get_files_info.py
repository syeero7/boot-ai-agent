import os


def get_files_info(working_directory, directory="."):
    try:
        file_path = os.path.abspath(os.path.join(working_directory, directory))
        cwd = os.path.realpath(os.path.join(os.getcwd(), working_directory))
        if os.path.commonpath([cwd, file_path]) != cwd:
            raise Exception(
                f'Cannot list "{directory}" as it is outside the permitted working directory'
            )

        if not os.path.isdir(file_path):
            raise Exception(f'"{directory}" is not a directory')

        files = os.listdir(file_path)
        file_info = []
        for file in files:
            x_path = os.path.join(file_path, file)
            x_size = os.path.getsize(x_path)
            is_dir = os.path.isdir(x_path)

            file_info.append(f"- {file}: file_size={x_size} bytes, is_dir={is_dir}")

        return "\n".join(file_info)
    except Exception as e:
        return f"Error: {e}"
