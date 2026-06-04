from setuptools import setup

setup(
    name="minecraft-notepad",
    version="1.0.0",
    author="Domantas Antuzis",
    author_email="antuzisdomantas@gmail.com",
    description="A Minecraft-themed notepad application",
    long_description=open("README.md", "r", encoding="utf-8").read() if open("README.md", "r", encoding="utf-8").exists() else "",
    long_description_content_type="text/markdown",
    url="https://github.com/DomantasAntuzis/minecraft-notepad",
    project_urls={"Repository": "https://github.com/DomantasAntuzis/minecraft-notepad"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: X11 Applications",
        "Topic :: Multimedia :: Graphics :: Viewers",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PyQt6>=6.6.0",
        "Pillow>=10.0.0",
    ],
    package_dir={"": "."},
    py_modules=["main"],
    data_files=[
        ("assets", ["assets/book.png", "assets/backward-arrow.png", "assets/forward-arrow.png", "assets/MinecraftRegular-Bmg3.otf"]),
    ],
    entry_points={"gui_scripts": ["minecraft-notepad=main:main"]},
)
