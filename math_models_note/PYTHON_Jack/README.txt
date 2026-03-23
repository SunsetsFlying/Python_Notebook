# 配置Anaconda+VScode+Juyter Notebook环境

## 安装anaconda

首先进入清华大学镜像站并下载安装包：

https://mirrors.tuna.tsinghua.edu.cn/anaconda/archive/?C=M&O=D

然后点击安装包安装，注意不要添加环境变量（add ... environment vXX）

结束后自己配置环境变量：右键桌面上“此电脑”并选择属性，进入后选择高级系统设置，点击环境变量，在系统变量中找到Path，双击打开，在变量值中添加anaconda的安装路径，如：

```
C:\anaconda3
C:\anaconda3\Scripts 
C:\anaconda3\Library\mingw-w64\bin
C:\anaconda3\Library\usr\bin 
C:\anaconda3\Library\bin

```

注意：这里是以把anaconda安装到C盘为例，大家根据实际情况把文件夹的位置放到环境变量的Path里

配置完后按住Win和R键，输入cmd，打开命令行窗口，输入conda list，如果出现如下界面，则说明安装成功，如果报错那就是环境变量不对！

## 安装VScode

首先进入VScode官网：https://code.visualstudio.com/

然后点击下载，选择安装包下载，安装完成后打开VScode，在VScode中搜索并安装Python插件，安装完成后重启VScode

## 安装Jupyter Notebook

首先打开VScode，在VScode中搜索并安装中文插件（一般他会自动从右下角出来），安装完成后重启VScode，vscode会变成中文的

然后安装以下插件：

- Python（列表有很多，选第一个）
- Jupyter（列表有很多，选第一个）
- CodeGeeX

