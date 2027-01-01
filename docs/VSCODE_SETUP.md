# VS Code setup for Unity

## 1. Install prerequisites
- **Unity Hub + Unity Editor** (the version this project targets).
- **.NET SDK** (8.0 or newer LTS): https://dotnet.microsoft.com/download. Check with `dotnet --version`. The C# extensions use it for IntelliSense and analysis. Unity compiles your scripts with its own bundled compiler, so this SDK is only for editor tooling.
- **VS Code**: https://code.visualstudio.com

## 2. Install extensions
Open the project folder in VS Code and accept the "Install recommended extensions" prompt (from `.vscode/extensions.json`). This installs:
- **C# Dev Kit** and **C#** (`ms-dotnettools`)
- **Unity** (`visualstudiotoolsforunity.vstuc`), which adds Unity debugging and integration

Sign-in for C# Dev Kit may be requested; the Community license is free for individuals.

## 3. Set VS Code as Unity's script editor
1. In Unity: **Edit > Preferences > External Tools** (on macOS: Unity > Settings).
2. Set **External Script Editor** to **Visual Studio Code**. If it isn't listed, choose Browse and select the VS Code executable.
3. In **Package Manager**, make sure **Visual Studio Editor** (`com.unity.ide.visualstudio`) is installed and up to date. It generates the project files VS Code needs.
4. Back in External Tools, click **Regenerate project files** if IntelliSense looks wrong.

Double-clicking a script in Unity should now open it in VS Code.

## 4. Debugging
With the Unity extension installed, open the Run and Debug view, choose **Attach to Unity**, then press Play in the Editor.

## Notes
- `Library`, `Temp`, `Logs`, `obj` and generated `.csproj`/`.sln` files are hidden from the VS Code explorer, search and file watcher (see `.vscode/settings.json`) and are git-ignored.
- `.meta` files are hidden in the explorer but must still be committed with their assets.
