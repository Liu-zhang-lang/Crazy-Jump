import importlib as ipl
import subprocess as sp
import time as tm
import sys
def check_lib(needPackages):
    print("运行这个程序需要一些库，现在检查这些库是否已安装")
    missPackages={}
    for imp_name,ins_name in needPackages.items(): #imp_name为在程序中导入所写的名称，ins_name为调用命令安装库的名称
        try:
            ipl.import_module(imp_name)
            print(f"\033[32m✓\033[0m [{ins_name}]库已安装")
        except ImportError:
            missPackages[imp_name]=ins_name
            print(f"\033[31m✗\033[0m [{ins_name}]库未安装")
        tm.sleep(0.2)
    if missPackages:
        print("发现未安装的库：")
        for imp_name,ins_name in missPackages.items():
            print(f"· {ins_name}")
        st=input("是否自动安装？（Y/n）：")
        if st.lower()=="n":
            st=input("不安装库将无法游玩，您确定不安装吗？（Y/n）：")
            if st.lower()=="n":
                print("程序已退出")
                exit()
        print("正在自动安装缺失的库")
        missPackages2=[]
        for imp_name,ins_name in missPackages.items():
            try:
                sp.check_call([sys.executable,"-m","pip","install",ins_name,"-i","https://pypi.tuna.tsinghua.edu.cn/simple"])
                print(f"\033[32m✓\033[0m [{ins_name}]库安装成功")
            except sp.CalledProcessError:
                missPackages2.append(ins_name)
                print(f"\033[31m✗\033[0m [{ins_name}]库安装失败")
            tm.sleep(0.2)
        if missPackages2:
            print("\033[31m✗\033[0m 部分库安装失败：")
            for ins_name in missPackages2:
                print(f"· {ins_name}")
            print("可能的解决方案：")
            print("1. 检查网络连接是否正常")
            print("2. 检查是否已安装 python")
            print(f"3. 检查 python 版本是否支持这些库（如 pygame），若不支持，请升级/降级 python 版本（当前版本：{sys.version}）")
            print("4. 检查这些库的官网是否宕机")
            print("5. 您也可以在终端使用以下命令手动安装缺少的包：")
            for ins_name in missPackages2:
                print(f"· pip install {ins_name}")
                tm.sleep(0.2)
            print("程序已退出")
            exit()
    print("\033[32m✓\033[0m 所有库都已安装完毕")