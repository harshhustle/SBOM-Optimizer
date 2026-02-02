import os
import shutil
import tempfile
import git
from pathlib import Path

class GitOperations:
    @staticmethod
    def clone_repo(repo_url: str) -> str:
        """
        Clones a git repository to a temporary directory.
        Returns the path to the cloned directory.
        """
        try:
            temp_dir = tempfile.mkdtemp(prefix="sbom_optimizer_")
            print(f"Cloning {repo_url} to {temp_dir}")
            git.Repo.clone_from(repo_url, temp_dir, depth=1)
            return temp_dir
        except Exception as e:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
            raise Exception(f"Failed to clone repository: {str(e)}")

    @staticmethod
    def cleanup_repo(path: str):
        """
        Removes the temporary directory.
        """
        if os.path.exists(path):
            try:
                # helper to remove readonly files on windows
                def onerror(func, path, exc_info):
                    import stat
                    if not os.access(path, os.W_OK):
                        os.chmod(path, stat.S_IWUSR)
                        func(path)
                    else:
                        raise
                
                shutil.rmtree(path, onerror=onerror)
            except Exception as e:
                print(f"Error cleaning up {path}: {e}")
