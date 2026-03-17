# 指定 CMake 的最低版本要求
cmake_minimum_required(VERSION 3.10)

# 定义项目名称为 cdemo，使用 C 语言
project(cdemo C)

# 设置 C 语言标准为 C11
set(CMAKE_C_STANDARD 11)

# 设置可执行文件输出目录为 bin/
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

# 创建可执行文件 main，包含以下源文件
add_executable(main
    main.c        # 主程序入口
    io_demo.c     # 输入输出功能
    file_demo.c   # 文件操作功能
)
