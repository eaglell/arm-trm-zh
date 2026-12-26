##### ​C8.2.247
FMMLA (non-widening)

##### C8.2.247 FMMLA (non-widening)

Floating-point matrix multiply-accumulate

This instruction supports half-precision, single-precision, and double-precision data types in a 2x2 matrix contained in segments of 64, 128, or 256 bits, respectively. It multiplies the 2x2 matrix in each segment of the first source vector by the 2x2 matrix in the corresponding segment of the second source vector. The products are rounded before they are summed to generate the sum-of-products, and the sum-of-products is rounded before accumulation into the 2x2 matrix in the corresponding segment of the destination vector. This is equivalent to performing a 2-way dot product per destination element.

This instruction is unpredicated.

The half-precision and single-precision variants are vector length agnostic. The double-precision variant requires that the Effective SVE vector length is at least 256 bits.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-247-FMMLA--non-widening-?lang=en#isa_fmmla_z_zzz_iclass_16_bit_element" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-247-FMMLA--non-widening-?lang=en#isa_fmmla_z_zzz_iclass_16_bit_element">16-bit element</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-247-FMMLA--non-widening-?lang=en#isa_fmmla_z_zzz_iclass_32_bit_element" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-247-FMMLA--non-widening-?lang=en#isa_fmmla_z_zzz_iclass_32_bit_element">32-bit element</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-247-FMMLA--non-widening-?lang=en#isa_fmmla_z_zzz_iclass_64_bit_element" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-247-FMMLA--non-widening-?lang=en#isa_fmmla_z_zzz_iclass_64_bit_element">64-bit element</a>

###### 16-bit element

###### (FEAT_SVE2p2 && FEAT_F16MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac3c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac3c" />

</div>

###### Encoding

<div>

    FMMLA  <Zda>.H, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) || !IsFeatureImplemented(FEAT_F16MM) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### 32-bit element

###### (FEAT_F32MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2fd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2fd" />

</div>

###### Encoding

<div>

    FMMLA  <Zda>.S, <Zn>.S, <Zm>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_F32MM) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 32;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### 64-bit element

###### (FEAT_F64MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac29?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac29" />

</div>

###### Encoding

<div>

    FMMLA  <Zda>.D, <Zn>.D, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_F64MM) then EndOfDecode(Decode_UNDEF); end;
    if MaxImplementedVL() < 256 then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 64;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fmmla_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmmla_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmmla_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    if VL < esize * 4 then EndOfDecode(Decode_UNDEF); end;
    let segments : integer  = VL DIV (4 * esize);
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL) = Zeros{VL};
    var op1, op2 : bits(4*esize);
    var res, addend : bits(4*esize);
    for s = 0 to segments-1 do
        op1 = GetElem{4*esize, VL}(operand1, s);
        op2 = GetElem{4*esize, VL}(operand2, s);
        addend = GetElem{4*esize, VL}(operand3, s);
        res    = FPMatMulAdd{4*esize}(addend, op1, op2, esize, FPCR());
        result = SetElem{VL, 4*esize}(result, s, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
