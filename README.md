

<div align="center">
  <img src="./cas.svg" alt="CAS Logo" width="200">

## H3C CAS Login Password Decrypter
适用于H3C CAS云计算管理平台的密码解密工具
</div>
<br>

This is tool can be used to decrypt H3C CAS operator login password, which stored as `sql/vservice.TBL_OPERATOR - PASSWORD` in the database.  


Usage: 
```
python3 -m pip install pycryptodome
python3 decrypt.py [ciphertext]
```
Example for default password `admin`:
```
$ python3 decrypt.py L48dyUHQrDQ=
'L48dyUHQrDQ=' -> 'admin'
```
Tested on `V5.0 (E0530) 2012-2019`  


## Other Information:
SQL user `root` login password: `1q2w3e@4R`  
Operation log storage: `vservice.TBL_OPERLOG`

------

Encrypt key got from `/var/lib/tomcat8/webapps/cas/WEB-INF/lib/vmc.jar`
```
private static final byte[] f = "li_01010".getBytes();
```

Maybe ssh manage:
```
    public static void main(String[] strArr) {
        try {
            SecureShellManagerImpl secureShellManagerImpl = new SecureShellManagerImpl();
            keygen();
            keycopy(secureShellManagerImpl, "seccenter", "1q2w3e", "192.168.0.3");
            setKnownHosts("seccenter", "1q2w3e", "192.168.0.3");
        } catch (Exception e) {
            a.error(null, e);
        }
    }
```