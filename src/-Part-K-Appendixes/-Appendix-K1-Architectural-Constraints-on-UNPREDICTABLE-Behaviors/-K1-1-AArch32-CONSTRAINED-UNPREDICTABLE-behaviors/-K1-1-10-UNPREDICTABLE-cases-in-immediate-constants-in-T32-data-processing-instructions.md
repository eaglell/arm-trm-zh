##### ​K1.1.10 UNPREDICTABLE cases
in immediate constants in T32 data-processing instructions

##### K1.1.10 <span class="small">UNPREDICTABLE</span> cases in immediate constants in T32 data-processing instructions

The description of immediate constants in T32 data processing <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga">Modified immediate constants in T32 instructions</a> include constant values that were <span class="small">UNPREDICTABLE</span> in Armv7. <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-1-Format-of-instruction-descriptions/-F1-1-3-Instruction-encodings?lang=en#babgdfib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-1-Format-of-instruction-descriptions/-F1-1-3-Instruction-encodings?lang=en#babgdfib">Instruction encodings</a> describes 32-bit T32 instructions as {`hw1`, `hw2`}, where `hw1` is the left-hand halfword in the 32-bit encoding diagram for the instruction. The <span class="small">UNPREDICTABLE</span> cases are those where both:

- `hw2`\[7:0\] == `0b0000000`.

- `hw1`\[10\] == `0` and either:

  - `hw2`\[14:12\] == `0b001`.

  - `hw2`\[14:12\] == `0b010`.

  - `hw2`\[14:12\] == `0b011`.

From the introduction of the Armv8 architecture, the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is that these encodings produce the value `0b0000000`.
