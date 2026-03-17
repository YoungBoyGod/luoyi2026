# C 项目编译手册

本文档介绍如何编译 cdemo 项目的三种方法。

## 项目结构

```
cdemo/
├── main.c          # 主程序入口
├── io_demo.c       # 输入输出功能
├── file_demo.c     # 文件操作功能
├── demo.h          # 头文件
└── CMakeLists.txt  # CMake 配置文件
```

---

## 方法一：使用 GCC 直接编译

### 优点
- 简单直接，适合小项目
- 不需要额外工具

### 编译命令

```bash
gcc main.c io_demo.c file_demo.c -o main
```

### 运行

```bash
./main
```

### 清理

```bash
rm main
```

---

## 方法二：使用 CMake + Make

### 前置要求

确保已安装 CMake：
```bash
cmake --version
```

如果没有安装：
```bash
brew install cmake
```

### 编译步骤

1. **创建构建目录**
```bash
mkdir build
cd build
```

2. **生成 Makefile**
```bash
cmake ..
```

3. **编译项目**
```bash
make
```

或使用 CMake 统一命令：
```bash
cmake --build .
```

4. **运行程序**
```bash
./bin/main
```

### 清理

```bash
# 清理编译产物
make clean

# 完全删除构建目录
cd ..
rm -rf build
```

---

## 方法三：使用 CMake + Ninja（推荐）

### 优点
- 编译速度最快
- 自动并行编译
- 输出简洁清晰

### 前置要求

1. 安装 CMake（同方法二）

2. 安装 Ninja：
```bash
brew install ninja
```

验证安装：
```bash
ninja --version
```

### 编译步骤

1. **创建构建目录**
```bash
mkdir build
cd build
```

2. **使用 Ninja 生成器**
```bash
cmake -G Ninja ..
```

3. **编译项目**
```bash
ninja
```

4. **运行程序**
```bash
./bin/main
```

### 清理

```bash
# 清理编译产物
ninja clean

# 完全删除构建目录
cd ..
rm -rf build
```

---

## 快速命令参考

### 一键编译（GCC）
```bash
gcc main.c io_demo.c file_demo.c -o main && ./main
```

### 一键编译（CMake + Make）
```bash
mkdir -p build && cd build && cmake .. && make && ./bin/main
```

### 一键编译（CMake + Ninja）
```bash
mkdir -p build && cd build && cmake -G Ninja .. && ninja && ./bin/main
```

---

## 常见问题

### Q: 如何重新编译？

**GCC 方式：**
直接重新运行编译命令即可。

**CMake 方式：**
```bash
cd build
cmake --build .  # 或 make / ninja
```

### Q: 修改了 CMakeLists.txt 怎么办？

需要重新生成构建文件：
```bash
cd build
cmake ..  # 或 cmake -G Ninja ..
```

### Q: 如何完全清理项目？

```bash
rm -rf build
rm main  # 如果用 GCC 直接编译的话
```

---

## 编译选项说明

### CMakeLists.txt 关键配置

- `cmake_minimum_required(VERSION 3.10)` - CMake 最低版本
- `project(cdemo C)` - 项目名称和语言
- `set(CMAKE_C_STANDARD 11)` - 使用 C11 标准
- `CMAKE_RUNTIME_OUTPUT_DIRECTORY` - 可执行文件输出目录
- `add_executable()` - 定义可执行文件和源文件

---

## 推荐工作流

对于这个小项目，推荐使用 **CMake + Ninja**：

```bash
# 首次编译
mkdir build && cd build
cmake -G Ninja ..
ninja
./bin/main

# 后续修改代码后
ninja
./bin/main
```

简单快速，适合日常开发。
