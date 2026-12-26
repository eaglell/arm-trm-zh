##### ​F1.3.1 The Condition code field in A32
instruction encodings

##### F1.3.1 The Condition code field in A32 instruction encodings

Every conditional A32 instruction contains a 4-bit Condition code field, the `cond` field, in bits 31-28:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac8d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac8d" />

</div>

This field contains one of the values `0b0000`-`0b1110`, as shown in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#tbl_chdcgdjb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#tbl_chdcgdjb">Table F1-1</a>. Most instruction mnemonics can be extended with the letters defined in the <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#cjacfibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-3-Conditional-execution?lang=en#cjacfibb">Mnemonic extension</a> column of that table.

If the *always* (`AL`) condition is specified, the instruction is executed irrespective of the value of the Condition flags. The absence of a Condition code on an instruction mnemonic implies the `AL` Condition code.
