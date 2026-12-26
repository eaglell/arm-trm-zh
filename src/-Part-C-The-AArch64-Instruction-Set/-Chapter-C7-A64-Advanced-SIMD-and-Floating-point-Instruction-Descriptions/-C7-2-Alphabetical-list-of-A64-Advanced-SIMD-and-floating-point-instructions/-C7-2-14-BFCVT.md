##### ​C7.2.14
BFCVT

##### C7.2.14 BFCVT

Single-precision convert to BFloat16 (scalar)

This instruction converts the single-precision floating-point value in the 32-bit SIMD&FP source register to BFloat16 format and writes the result in the 16-bit SIMD&FP destination register.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.BF16 indicates whether this instruction is supported.

This instruction is legal in Streaming SVE mode.

###### Single-precision to BFloat16

###### (FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b036?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b036" />

</div>

###### Encoding

<div>

    BFCVT  <Hd>, <Sn>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_BF16) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);

</div>

###### Assembler Symbols

\<Hd\>  
<a href="" id="isa_bfcvt_float_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_bfcvt_float_sn">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let operand : bits(32) = V{32}(n);
    let merge : boolean = IsMerging(FPCR());
    var result : bits(128) = if merge then V{128}(d) else Zeros{128};
    result[0+:16] = FPConvertBF(operand, FPCR());
    V{128}(d) = result;

</div>
