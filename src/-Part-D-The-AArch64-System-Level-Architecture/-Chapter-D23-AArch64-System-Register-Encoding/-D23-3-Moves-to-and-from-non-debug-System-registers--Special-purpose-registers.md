#### ​D23.3 Moves to and from non-debug System
registers, Special-purpose registers

#### D23.3 Moves to and from non-debug System registers, Special-purpose registers

The instructions that move data to and from non-debug System registers are encoded with `op0`== `0b11`, except that some of this encoding space is reserved for <span class="small">IMPLEMENTATION DEFINED</span> functionality. The encoding of these instructions is:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b00d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b00d" />

</div>

The value of `CRn` provides the next level of decode of these instructions, as follows:

`CRn` == { `0b0000`, `0b0001`, `0b0010`, `0b0011`, `0b0101`, `0b0110`, `0b0111`, `0b1001`, `0b1010`, `0b1100`, `0b1101`, `0b1110`}  
See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#beijbefg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#beijbefg">Instructions for accessing non-debug System registers</a>.

`CRn` == { `0b0100`}  
See <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-5-op0----0b11--Moves-to-and-from-non-debug-System-registers-and-Special-purpose-registers?lang=en#cihdehgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-1-The-System-instruction-class-encoding-space/-C5-1-5-op0----0b11--Moves-to-and-from-non-debug-System-registers-and-Special-purpose-registers?lang=en#cihdehgb">Instructions for accessing Special-purpose registers</a>.

`CRn`=={ `0b1011`, `0b1111`}  
See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-2-Reserved-encodings-for-IMPLEMENTATION-DEFINED-registers?lang=en#beicjbih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-2-Reserved-encodings-for-IMPLEMENTATION-DEFINED-registers?lang=en#beicjbih">Reserved encodings for <span class="small">IMPLEMENTATION DEFINED</span> registers</a>.
