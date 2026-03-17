#include <stdio.h>
#include "file_demo.h"

void file_write_demo(char *name, int age) {
    // 使用统一的构建配置宏
    #ifdef PRODUCT_RELEASE
    printf("[File模块] Release 模式 - 优化的文件操作\n");
    #elif defined(PRODUCT_DEBUG)
    printf("[File模块] Debug 模式 - 文件操作详细跟踪\n");
    #else
    printf("[File模块] 默认模式\n");
    #endif

    FILE *file = fopen("user_info.txt", "w");
    if (file == NULL) {
        printf("无法创建文件\n");
        return;
    }
    fprintf(file, "姓名: %s\n", name);
    fprintf(file, "年龄: %d\n", age);
    fclose(file);
    printf("信息已保存到 user_info.txt\n");
}

void file_read_demo() {
    FILE *file = fopen("user_info.txt", "r");
    if (file == NULL) {
        printf("无法打开文件\n");
        return;
    }

    printf("\n从文件读取的内容:\n");
    char line[100];
    while (fgets(line, sizeof(line), file) != NULL) {
        printf("%s", line);
    }
    fclose(file);
}
