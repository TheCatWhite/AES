import pyAesCrypt


pwd = "bonjour_je_suis_Ryan"
pyAesCrypt.encryptFile("input/text.txt" , "encrypted/text.aes" , pwd)
pyAesCrypt.decryptFile("encrypted/text.aes", "output/decrypt.txt" , pwd)