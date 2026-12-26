##### ​K1.1.11 UNPREDICTABLE cases
in immediate constants in Advanced SIMD instructions

##### K1.1.11 <span class="small">UNPREDICTABLE</span> cases in immediate constants in Advanced SIMD instructions

The description of immediate constants in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#cjaidjdj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#cjaidjdj">Modified immediate constants in T32 and A32 Advanced SIMD instructions</a> include constant values that were <span class="small">UNPREDICTABLE</span> in Armv7. The <span class="small">UNPREDICTABLE</span> cases are those where:

- The bits that the encoding diagram shows as `abcd` are all 0.

  In the A32 encoding these are bits\[24, 18:6, 3:0\]. In the T32 encoding they are bits {`hw1`\[12, 2:0\], `hw2`\[3:0\]}.

- The bits that the encoding diagram shows as `cmode[3:1]` are one of {`0b001`, `0b010`, `0b011`, `0b101`, `0b110`}.

  In the A32 encoding these are bits\[11:9\]. In the T32 encoding they are bits `hw2`\[11:9\].

From the introduction of the Armv8 architecture, the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is that these encodings produce an immediate constant value of zero.
