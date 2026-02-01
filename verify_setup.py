"""
BURNOUT-X System Verification Script
Checks if all components are properly set up
"""
import sys
import subprocess
from pathlib import Path
from typing import Tuple, List

# ANSI color codes
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_header(text: str):
    """Print section header"""
    print(f"\n{BLUE}{'=' * 60}{RESET}")
    print(f"{BLUE}{text.center(60)}{RESET}")
    print(f"{BLUE}{'=' * 60}{RESET}\n")

def print_check(name: str, status: bool, message: str = ""):
    """Print check result"""
    symbol = f"{GREEN}✓{RESET}" if status else f"{RED}✗{RESET}"
    print(f"{symbol} {name:<40} {message}")

def check_python_version() -> Tuple[bool, str]:
    """Check Python version"""
    version = sys.version_info
    required = (3, 10)
    
    if version >= required:
        return True, f"v{version.major}.{version.minor}.{version.micro}"
    else:
        return False, f"v{version.major}.{version.minor}.{version.micro} (requires 3.10+)"

def check_command(command: str) -> Tuple[bool, str]:
    """Check if command exists"""
    try:
        result = subprocess.run(
            [command, '--version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            version = result.stdout.split('\n')[0]
            return True, version
        return False, "Not found"
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False, "Not found"

def check_file_exists(path: Path) -> bool:
    """Check if file exists"""
    return path.exists()

def check_directory_exists(path: Path) -> bool:
    """Check if directory exists"""
    return path.is_dir()

def check_python_packages() -> List[Tuple[str, bool, str]]:
    """Check required Python packages"""
    packages = [
        'fastapi',
        'uvicorn',
        'pydantic',
        'xgboost',
        'shap',
        'pandas',
        'numpy',
        'scikit-learn'
    ]
    
    results = []
    for package in packages:
        try:
            result = subprocess.run(
                [sys.executable, '-m', 'pip', 'show', package],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                # Extract version
                for line in result.stdout.split('\n'):
                    if line.startswith('Version:'):
                        version = line.split(':')[1].strip()
                        results.append((package, True, f"v{version}"))
                        break
            else:
                results.append((package, False, "Not installed"))
        except subprocess.TimeoutExpired:
            results.append((package, False, "Check timeout"))
    
    return results

def main():
    """Run all verification checks"""
    print_header("BURNOUT-X SYSTEM VERIFICATION")
    
    # Project structure
    print_header("Project Structure")
    
    base_path = Path(__file__).parent
    
    checks = [
        ("Backend directory", base_path / "backend"),
        ("Frontend directory", base_path / "frontend"),
        ("Docs directory", base_path / "docs"),
        ("README.md", base_path / "README.md"),
        ("docker-compose.yml", base_path / "docker-compose.yml"),
    ]
    
    for name, path in checks:
        exists = check_file_exists(path) or check_directory_exists(path)
        print_check(name, exists)
    
    # System requirements
    print_header("System Requirements")
    
    # Python
    py_ok, py_msg = check_python_version()
    print_check("Python 3.10+", py_ok, py_msg)
    
    # Node.js
    node_ok, node_msg = check_command('node')
    print_check("Node.js", node_ok, node_msg)
    
    # npm
    npm_ok, npm_msg = check_command('npm')
    print_check("npm", npm_ok, npm_msg)
    
    # Git
    git_ok, git_msg = check_command('git')
    print_check("Git", git_ok, git_msg)
    
    # Backend setup
    print_header("Backend Setup")
    
    backend_checks = [
        ("Virtual environment", base_path / "backend" / "venv"),
        ("requirements.txt", base_path / "backend" / "requirements.txt"),
        (".env file", base_path / "backend" / ".env"),
        ("Models directory", base_path / "backend" / "models"),
    ]
    
    for name, path in backend_checks:
        exists = check_file_exists(path) or check_directory_exists(path)
        status = "✓" if exists else "⚠ (will be created)"
        print_check(name, exists, status if not exists else "")
    
    # Check Python packages (if venv exists)
    venv_path = base_path / "backend" / "venv"
    if venv_path.exists():
        print("\nPython Packages:")
        packages = check_python_packages()
        for package, installed, version in packages:
            print_check(f"  {package}", installed, version)
    
    # Frontend setup
    print_header("Frontend Setup")
    
    frontend_checks = [
        ("package.json", base_path / "frontend" / "package.json"),
        ("node_modules", base_path / "frontend" / "node_modules"),
        ("src directory", base_path / "frontend" / "src"),
        ("tailwind.config.js", base_path / "frontend" / "tailwind.config.js"),
    ]
    
    for name, path in frontend_checks:
        exists = check_file_exists(path) or check_directory_exists(path)
        status = "✓" if exists else "⚠ (run npm install)"
        print_check(name, exists, status if not exists else "")
    
    # Summary
    print_header("Summary")
    
    all_checks = [
        py_ok, node_ok, npm_ok, git_ok,
        check_file_exists(base_path / "backend" / "requirements.txt"),
        check_file_exists(base_path / "frontend" / "package.json"),
    ]
    
    if all(all_checks):
        print(f"{GREEN}✓ All critical checks passed!{RESET}")
        print(f"\n{YELLOW}Next steps:{RESET}")
        print("  1. Run: cd backend && python train_model.py")
        print("  2. Run: start.bat (Windows) or ./start.sh (Unix)")
        print("  3. Open: http://localhost:3000")
    else:
        print(f"{RED}✗ Some checks failed{RESET}")
        print(f"\n{YELLOW}Please fix the issues above and run this script again.{RESET}")
    
    print(f"\n{BLUE}{'=' * 60}{RESET}\n")

if __name__ == "__main__":
    main()
