##### ​C3.10.22 Cryptography support

##### C3.10.22 Cryptography support

###### C3.10.22.1 AES-128 instructions

AES-128 is a 128-bit block cipher that is calculated using a combination of linear EOR operations, the use of rotations by fixed values, and a set of 8-bit non-linear substitutions.

The `AESE`, `AESMC`, and `AESEMC` instructions accelerate a single encryption round, and the `AESD`, `AESIMC`, and `AESDIMC` instructions accelerate a single decryption round. These instructions read a 16-byte state from a 128-bit segment of the first source vectors, and a round key from a 128-bit segment of the second source vector.

The AES instructions are unpredicated.

| Mnemonic  | Instruction                                                      | See                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-----------|------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `AESD`    | AES single round decryption                                      | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-19-AESD--vectors-?lang=en#isa_aesd_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-19-AESD--vectors-?lang=en#isa_aesd_z_zz">AESD (vectors)</a>     |
|           | Multi-vector AES single round decryption                         | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-18-AESD--indexed-?lang=en#isa_aesd_mz_zzi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-18-AESD--indexed-?lang=en#isa_aesd_mz_zzi">AESD (indexed)</a> |
| `AESDIMC` | Multi-vector AES single round decryption and inverse mix columns | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-20-AESDIMC?lang=en#isa_aesdimc_mz_zzi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-20-AESDIMC?lang=en#isa_aesdimc_mz_zzi">AESDIMC</a>                |
| `AESE`    | AES single round encryption                                      | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-22-AESE--vectors-?lang=en#isa_aese_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-22-AESE--vectors-?lang=en#isa_aese_z_zz">AESE (vectors)</a>     |
|           | Multi-vector AES single round encryption                         | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-21-AESE--indexed-?lang=en#isa_aese_mz_zzi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-21-AESE--indexed-?lang=en#isa_aese_mz_zzi">AESE (indexed)</a> |
| `AESEMC`  | Multi-vector AES single round encryption and mix columns         | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-23-AESEMC?lang=en#isa_aesemc_mz_zzi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-23-AESEMC?lang=en#isa_aesemc_mz_zzi">AESEMC</a>                     |
| `AESIMC`  | AES inverse mix columns                                          | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-24-AESIMC?lang=en#isa_aesimc_z_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-24-AESIMC?lang=en#isa_aesimc_z_z">AESIMC</a>                           |
| `AESMC`   | AES mix columns                                                  | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-25-AESMC?lang=en#isa_aesmc_z_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-25-AESMC?lang=en#isa_aesmc_z_z">AESMC</a>                                |

Table C3-224 AES-128 instructions

###### C3.10.22.2 SHA-3 instructions

The SHA-3 instructions accelerate the SHA-3 hash algorithm.

The SHA-3 hash is based on a running digest of 1600 bits, arranged as a five by five array of 64-bit values. The instructions map the 25 64-bit values into 25 vector registers, with each 64-bit value occupying the same 64-bit element in each vector. A series of transformations is done on these registers during a round of the SHA-3 hash calculation.

Two or more parallel SHA-3 hash calculations are combined as a SIMD operation, where one calculation operates on the 0th 64-bit element of each vector, and the other calculation operates on the first 64-bit element of each vector. The SIMD operation is useful for the fast parallel hash algorithm recently introduced into the SHA-3 standard that allows a single input stream to be calculated using multiple SHA-3 hashes in parallel.

The SHA3 instructions are unpredicated.

<div>

| Mnemonic | Instruction                               | See                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|----------|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `RAX1`   | Bitwise rotate left by 1 and exclusive-OR | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-545-RAX1?lang=en#isa_rax1_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-545-RAX1?lang=en#isa_rax1_z_zz">RAX1</a> |

Table C3-225 SHA-3 instructions

</div>

See also <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-9-Bitwise-ternary-logical-instructions?lang=en#ceghaicfc2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-10-Data-processing---SVE2/-C3-10-9-Bitwise-ternary-logical-instructions?lang=en#ceghaicfc2">Bitwise ternary logical instructions</a>.

###### C3.10.22.3 SM4 instructions

SM4 is the standard Chinese symmetric encryption algorithm which can be accelerated using a similar approach to that used for AES.

SM4 is a 128-bit wide block cipher that is calculated using a combination of linear EOR operations, the use of fixed-value rotations, and a set of 8-bit non-linear substitutions.

- The `SM4E` instruction reads 16 bytes of input data from each 128-bit segment of the first source vector, and four iterations of 32-bit round keys from the corresponding 128-bit segments of the second source vector. Each input data block is encrypted by four rounds in accordance with the SM4 standard, and destructively placed in the corresponding segments of the first source vector.

- The `SM4EKEY` instruction reads four rounds of 32-bit input key values from each 128-bit segment of the first source vector, and four rounds of 32-bit constants from the corresponding 128-bit segment of the second source vector. The four rounds of output key values are derived in accordance with the SM4 standard, and placed in the corresponding segments of the destination vector.

The SM4 instructions are unpredicated.

<div>

| Mnemonic  | Instruction                   | See                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `SM4E`    | SM4 encryption and decryption | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-594-SM4E?lang=en#isa_sm4e_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-594-SM4E?lang=en#isa_sm4e_z_zz">SM4E</a>                |
| `SM4EKEY` | SM4 key updates               | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-595-SM4EKEY?lang=en#isa_sm4ekey_z_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-595-SM4EKEY?lang=en#isa_sm4ekey_z_zz">SM4EKEY</a> |

Table C3-226 SM4 instructions

</div>
