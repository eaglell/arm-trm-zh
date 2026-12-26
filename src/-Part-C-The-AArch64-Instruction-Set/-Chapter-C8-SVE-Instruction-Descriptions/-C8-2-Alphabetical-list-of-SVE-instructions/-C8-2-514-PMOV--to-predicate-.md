##### ​C8.2.514 PMOV
(to predicate)

##### C8.2.514 PMOV (to predicate)

Move predicate from vector

This instruction copies a packed bitmap, where bit value `'1'` represents TRUE and bit value `'0'` represents FALSE, from a portion of the source vector register to elements of the destination SVE predicate register.

Because the number of bits in an SVE predicate element scales with the vector element size, the behavior varies according to the specified element size.

- When the predicate element specifier is B, each bit \[N\] from the least-significant VL/8 bits in the source vector register is copied to bit \[N\] of the destination predicate register. The portion index, if specified, must be 0.
- When the predicate element specifier is H, each bit \[N\] within the indexed block of VL/16 bits in the source vector register is copied to bit \[N\*2\] of the destination predicate register, and the other bits in the predicate are set to zero. The portion index is in the range 0 to 1, inclusive.
- When the predicate element specifier is S, each bit \[N\] within the indexed block of VL/32 bits in the source vector register is copied to bit \[N\*4\] of the destination predicate register, and the other bits in the predicate are set to zero. The portion index is in the range 0 to 3, inclusive.
- When the predicate element specifier is D, each bit \[N\] within the indexed block of VL/64 bits in the source vector register is copied to bit \[N\*8\] of the destination predicate register, and the other bits in the predicate are set to zero. The portion index is in the range 0 to 7, inclusive.

The portion index is optional, defaulting to 0 if omitted.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi_iclass_byte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi_iclass_byte">Byte</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi_iclass_doubleword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi_iclass_doubleword">Doubleword</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi_iclass_halfword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi_iclass_halfword">Halfword</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi_iclass_word" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-514-PMOV--to-predicate-?lang=en#isa_pmov_p_zi_iclass_word">Word</a>

###### Byte

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a075?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a075" />

</div>

###### Encoding

<div>

    PMOV  <Pd>.B, <Zn>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let esize : integer{} = 8;
    let imm : integer = 0;

</div>

###### Doubleword

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b276?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b276" />

</div>

###### Encoding

<div>

    PMOV  <Pd>.D, <Zn>{[<imm>]}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let esize : integer{} = 64;
    let imm : integer = UInt(i3h::i3l);

</div>

###### Halfword

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899a0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899a0" />

</div>

###### Encoding

<div>

    PMOV  <Pd>.H, <Zn>{[<imm>]}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let esize : integer{} = 16;
    let imm : integer = UInt(i1);

</div>

###### Word

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad2b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad2b" />

</div>

###### Encoding

<div>

    PMOV  <Pd>.S, <Zn>{[<imm>]}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let esize : integer{} = 32;
    let imm : integer = UInt(i2);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_pmov_p_zi_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_pmov_p_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_pmov_p_zi_imm__83">​</a>

For the “Doubleword” variant: is the optional portion index, in the range 0 to 7, defaulting to 0, encoded in the “i3h:i3l” fields.

<a href="" id="isa_pmov_p_zi_imm__84">​</a>

For the “Halfword” variant: is the optional portion index, in the range 0 to 1, defaulting to 0, encoded in the “i1” field.

<a href="" id="isa_pmov_p_zi_imm__85">​</a>

For the “Word” variant: is the optional portion index, in the range 0 to 3, defaulting to 0, encoded in the “i2” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(operand[elements * imm + e]));
    end;
    P{PL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
