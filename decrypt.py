import base64
from Crypto.Cipher import DES
import sys

# Java 中的静态密钥
JAVA_KEY_STR = "li_01010"

def decrypt_des_ecb_base64(cipher_text_b64):
    """
    解密数据库中的密码
    :param cipher_text_b64: 数据库中存储的 Base64 编码的密文
    :return: 解密后的明文
    """
    # 1. 模拟 Java DESKeySpec 的行为：将密钥转为 bytes，不足8位补 \0
    key_bytes = JAVA_KEY_STR.encode('utf-8')
    key_bytes = key_bytes.ljust(8, b'\0')  # 补齐8位
    key_bytes = key_bytes[:8]              # 截取前8位 (DES密钥固定8字节)

    # 2. 将 Base64 密文解码为二进制字节
    try:
        cipher_bytes = base64.b64decode(cipher_text_b64)
    except Exception as e:
        return f"Base64解码失败: {e}"

    # 3. 初始化 DES 解密器 (ECB 模式)
    cipher = DES.new(key_bytes, DES.MODE_ECB)

    # 4. 执行解密
    decrypted_bytes = cipher.decrypt(cipher_bytes)

    # 5. 移除 PKCS5Padding 填充
    #    Java 使用了 PKCS5Padding，最后一个字节记录了填充的长度
    pad_len = decrypted_bytes[-1]
    # 验证填充是否合法，防止解密出乱码
    if pad_len < 1 or pad_len > 8:
        return "解密失败：填充字符不合法，可能密钥错误或密文损坏"
    
    unpadded_bytes = decrypted_bytes[:-pad_len]

    # 6. 将字节流转为字符串返回 (默认使用 UTF-8)
    try:
        return unpadded_bytes.decode('utf-8')
    except UnicodeDecodeError:
        # 如果 UTF-8 解码失败，尝试 GBK (如果应用跑在旧版 Windows 上)
        try:
            return unpadded_bytes.decode('gbk')
        except:
            return f"解密失败：无法识别的字符编码，原始字节为 {unpadded_bytes.hex()}"


if __name__ == "__main__":
    for cipher_text in sys.argv[1:]:
        print(f"'\033[1m{cipher_text.strip()}' -> '\033[1m{decrypt_des_ecb_base64(cipher_text.strip())}'")