##### ​C8.2.515 PMOV
(to vector)

##### C8.2.515 PMOV (to vector)

Move predicate to vector

This instruction copies the source SVE predicate register elements into the destination vector register as a packed bitmap with one bit per predicate element, where bit value `'1'` represents a TRUE predicate element, and bit value `'0'` represents a FALSE predicate element.

Because the number of bits in an SVE predicate element scales with the vector element size, the behavior varies according to the specified element size.

- When the predicate element specifier is B, every bit in the predicate register is copied to the least-significant VL/8 bits of the destination vector register. The portion index, if specified, must be 0.
- When the predicate element specifier is H, every second bit in the predicate register is copied to the indexed block of VL/16 bits in the destination vector register, where the portion index is in the range 0 to 1, inclusive.
- When the predicate element specifier is S, every fourth bit in the predicate register is copied to the indexed block of VL/32 bits in the destination vector register, where the portion index is in the range 0 to 3, inclusive.
- When the predicate element specifier is D, every eighth bit in the predicate register is copied to the indexed block of VL/64 bits in the destination vector register, where the portion index is in the range 0 to 7, inclusive.

The portion index is optional, defaulting to 0 if omitted. When the index is zero, the instruction writes zeros to the most significant VL-(VL/esize) bits of the destination vector register. When a nonzero index is specified, the packed bitmap is inserted into the destination vector register, and the unindexed blocks remain unchanged.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi_iclass_byte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi_iclass_byte">Byte</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi_iclass_doubleword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi_iclass_doubleword">Doubleword</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi_iclass_halfword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi_iclass_halfword">Halfword</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi_iclass_word" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-515-PMOV--to-vector-?lang=en#isa_pmov_z_pi_iclass_word">Word</a>

###### Byte

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cb1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cb1" />

</div>

###### Encoding

<div>

    PMOV  <Zd>, <Pn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Pn);
    let d : integer = UInt(Zd);
    let esize : integer{} = 8;
    let imm : integer = 0;

</div>

###### Doubleword

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b206?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b206" />

</div>

###### Encoding

<div>

    PMOV  <Zd>{[<imm>]}, <Pn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Pn);
    let d : integer = UInt(Zd);
    let esize : integer{} = 64;
    let imm : integer = UInt(i3h::i3l);

</div>

###### Halfword

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a162?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a162" />

</div>

###### Encoding

<div>

    PMOV  <Zd>{[<imm>]}, <Pn>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Pn);
    let d : integer = UInt(Zd);
    let esize : integer{} = 16;
    let imm : integer = UInt(i1);

</div>

###### Word

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aadf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aadf" />

</div>

###### Encoding

<div>

    PMOV  <Zd>{[<imm>]}, <Pn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Pn);
    let d : integer = UInt(Zd);
    let esize : integer{} = 32;
    let imm : integer = UInt(i2);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_pmov_z_pi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_pmov_z_pi_pn__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_pmov_z_pi_imm__83">​</a>

For the “Doubleword” variant: is the optional portion index, in the range 0 to 7, defaulting to 0, encoded in the “i3h:i3l” fields.

<a href="" id="isa_pmov_z_pi_imm__84">​</a>

For the “Halfword” variant: is the optional portion index, in the range 0 to 1, defaulting to 0, encoded in the “i1” field.

<a href="" id="isa_pmov_z_pi_imm__85">​</a>

For the “Word” variant: is the optional portion index, in the range 0 to 3, defaulting to 0, encoded in the “i2” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let operand : bits(PL) = P{PL}(n);
    var result : bits(VL);
    if imm == 0 then
        result = Zeros{VL};
    else
        result = Z{VL}(d);
    end;
    for e = 0 to elements-1 do
        result[elements * imm + e] = PredicateElement{PL}(operand, e, esize);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
