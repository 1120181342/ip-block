#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IP封堵文件发送脚本
使用QQ邮箱SMTP服务发送邮件
"""

import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from email.header import Header

# ==================== 配置区域 ====================
# 发件人邮箱
SENDER_EMAIL = "1620512746@qq.com"
# 收件人邮箱
RECIPIENT_EMAIL = "liux67@chinatelecom.cn"
# QQ邮箱SMTP授权码（不是邮箱密码，需要在QQ邮箱设置中开启SMTP并获取）
# 请将下面的字符串替换为你的实际授权码
EMAIL_PASSWORD = "your_authorization_code_here"
# 要发送的文件名（在当前目录下）
ATTACHMENT_FILENAME = "IP封堵"
# 邮件主题
EMAIL_SUBJECT = "IP封堵文件"
# 邮件正文
EMAIL_BODY = "您好，\n\n附件是IP封堵文件，请查收。\n\n此致\n敬礼"
# =================================================

# QQ邮箱SMTP服务器配置
SMTP_SERVER = "smtp.qq.com"
SMTP_PORT = 465  # SSL端口


def find_attachment_file(filename):
    """
    在当前目录下查找附件文件
    支持查找不同扩展名的文件
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 首先检查精确匹配
    exact_path = os.path.join(current_dir, filename)
    if os.path.exists(exact_path):
        return exact_path
    
    # 检查是否有扩展名的文件
    for f in os.listdir(current_dir):
        if f.startswith(filename) or filename in f:
            return os.path.join(current_dir, f)
    
    return None


def send_email_with_attachment():
    """
    发送带有附件的邮件
    """
    # 查找附件文件
    attachment_path = find_attachment_file(ATTACHMENT_FILENAME)
    
    if not attachment_path or not os.path.exists(attachment_path):
        print(f"错误：找不到文件 '{ATTACHMENT_FILENAME}'")
        print(f"请确保文件位于以下目录：{os.path.dirname(os.path.abspath(__file__))}")
        return False
    
    print(f"找到文件：{attachment_path}")
    
    # 创建邮件对象
    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECIPIENT_EMAIL
    msg['Subject'] = Header(EMAIL_SUBJECT, 'utf-8')
    
    # 添加邮件正文
    msg.attach(MIMEText(EMAIL_BODY, 'plain', 'utf-8'))
    
    # 添加附件
    filename = os.path.basename(attachment_path)
    try:
        with open(attachment_path, 'rb') as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
        
        encoders.encode_base64(part)
        part.add_header(
            'Content-Disposition',
            f'attachment; filename="{filename}"'
        )
        msg.attach(part)
    except Exception as e:
        print(f"读取附件文件时出错：{e}")
        return False
    
    print("正在连接SMTP服务器...")
    
    try:
        # 使用SSL连接SMTP服务器
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            # 登录邮箱
            print("正在登录邮箱...")
            server.login(SENDER_EMAIL, EMAIL_PASSWORD)
            
            # 发送邮件
            print("正在发送邮件...")
            server.sendmail(SENDER_EMAIL, RECIPIENT_EMAIL, msg.as_string())
        
        print("✓ 邮件发送成功！")
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("错误：邮箱认证失败")
        print("请检查：")
        print("1. 邮箱地址是否正确")
        print("2. SMTP授权码是否正确（注意：不是邮箱密码）")
        return False
        
    except smtplib.SMTPException as e:
        print(f"SMTP错误：{e}")
        return False
        
    except Exception as e:
        print(f"发送邮件时出错：{e}")
        return False


if __name__ == "__main__":
    print("=" * 50)
    print("IP封堵文件邮件发送工具")
    print("=" * 50)
    print(f"发件人：{SENDER_EMAIL}")
    print(f"收件人：{RECIPIENT_EMAIL}")
    print(f"附件：{ATTACHMENT_FILENAME}")
    print("=" * 50)
    
    # 检查授权码是否已设置
    if EMAIL_PASSWORD == "your_authorization_code_here":
        print("\n⚠  警告：请先在脚本中配置您的QQ邮箱SMTP授权码！")
        print("   请编辑 send_ip_block_email.py 文件，")
        print("   将 EMAIL_PASSWORD 变量的值替换为您的实际授权码。")
        print("\n获取QQ邮箱SMTP授权码的方法：")
        print("1. 登录QQ邮箱网页版")
        print("2. 进入「设置」→「账户」")
        print("3. 找到「POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV服务」")
        print("4. 开启「SMTP服务」（如果尚未开启）")
        print("5. 点击「生成授权码」，按照提示操作")
        print("6. 将生成的16位授权码填入脚本中")
    else:
        # 发送邮件
        success = send_email_with_attachment()
        
        if success:
            print("\n邮件已成功发送到 liux67@chinatelecom.cn")
        else:
            print("\n邮件发送失败，请检查错误信息后重试")
