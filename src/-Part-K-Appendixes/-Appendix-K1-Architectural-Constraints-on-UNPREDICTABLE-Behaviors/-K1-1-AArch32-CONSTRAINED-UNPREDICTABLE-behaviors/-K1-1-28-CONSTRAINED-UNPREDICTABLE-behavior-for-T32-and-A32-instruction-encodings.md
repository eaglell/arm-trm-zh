##### ​K1.1.28 CONSTRAINED
UNPREDICTABLE behavior for T32 and A32 instruction
encodings

##### K1.1.28 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior for T32 and A32 instruction encodings

The T32 and A32 instruction sets include encodings that result in <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior when they are decoded.

###### K1.1.28.1 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of CRC32 instruction encodings

In the T32 and A32 instruction sets, there are encodings of the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-135-CRC32B--CRC32H--CRC32W--CRC32X?lang=en#isa_crc32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-135-CRC32B--CRC32H--CRC32W--CRC32X?lang=en#isa_crc32">CRC32</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-136-CRC32CB--CRC32CH--CRC32CW--CRC32CX?lang=en#isa_crc32c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-136-CRC32CB--CRC32CH--CRC32CW--CRC32CX?lang=en#isa_crc32c">CRC32C</a> instructions that result in <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior. These encodings are listed in the following places in the T32 and A32 instruction sets:

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-4-Miscellaneous?lang=en#a32_encoding_index_crc32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-4-Miscellaneous?lang=en#a32_encoding_index_crc32">Cyclic Redundancy Check</a> for the A32 instruction set, with `sz = 11`.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-20-Data-processing--register-?lang=en#t32_encoding_index_dpint_2r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-20-Data-processing--register-?lang=en#t32_encoding_index_dpint_2r">Data-processing (two source registers)</a> for the T32 instruction set, with `op1 = 10x` and `op2 = 11`.

The <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior for these encodings is described in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-135-CRC32B--CRC32H--CRC32W--CRC32X?lang=en#isa_crc32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-135-CRC32B--CRC32H--CRC32W--CRC32X?lang=en#isa_crc32">CRC32</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-136-CRC32CB--CRC32CH--CRC32CW--CRC32CX?lang=en#isa_crc32c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-136-CRC32CB--CRC32CH--CRC32CW--CRC32CX?lang=en#isa_crc32c">CRC32C</a>.

###### K1.1.28.2 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of other A32 instruction encodings

In the A32 instruction set, there are encodings that result in <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior. These encodings are listed in:

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-19-Miscellaneous?lang=en#a32_encoding_index_uncondmisc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-19-Miscellaneous?lang=en#a32_encoding_index_uncondmisc">Miscellaneous</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-23-Memory-hints-and-barriers?lang=en#a32_encoding_index_uncondhints" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-23-Memory-hints-and-barriers?lang=en#a32_encoding_index_uncondhints">Memory hints and barriers</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-23-Memory-hints-and-barriers?lang=en#a32_encoding_index_barriers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-23-Memory-hints-and-barriers?lang=en#a32_encoding_index_barriers">Barriers</a>.

The <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is that an implementation must treat the encodings in one of the following ways:

- The instruction encoding is <span class="small">UNDEFINED</span>.

- The instruction encoding executes as a NOP.
