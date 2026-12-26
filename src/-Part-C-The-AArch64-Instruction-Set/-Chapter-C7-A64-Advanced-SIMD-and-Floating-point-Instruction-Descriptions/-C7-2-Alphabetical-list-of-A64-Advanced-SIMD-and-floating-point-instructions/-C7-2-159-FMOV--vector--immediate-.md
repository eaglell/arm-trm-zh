##### ​C7.2.159
FMOV (vector, immediate)

##### C7.2.159 FMOV (vector, immediate)

Floating-point move immediate (vector)

This instruction copies an immediate floating-point constant into every element of the SIMD&FP destination register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-159-FMOV--vector--immediate-?lang=en#isa_fmov_advsimd_iclass_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-159-FMOV--vector--immediate-?lang=en#isa_fmov_advsimd_iclass_half_precision">Half-precision</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-159-FMOV--vector--immediate-?lang=en#isa_fmov_advsimd_iclass_single_precision_and_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-159-FMOV--vector--immediate-?lang=en#isa_fmov_advsimd_iclass_single_precision_and_double_precision">Single-precision and double-precision</a>

###### Half-precision

###### (FEAT_AdvSIMD && FEAT_FP16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d6d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d6d" />

</div>

###### Encoding

<div>

    FMOV  <Vd>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FP16) then
        EndOfDecode(Decode_UNDEF);
    end;
    let rd : integer = UInt(Rd);
    let datasize : integer{} = 64 << UInt(Q);
    let imm8 : bits(8) = a::b::c::d::e::f::g::h;
    let imm16 : bits(16) = imm8[7]::NOT imm8[6]::Replicate{2}(imm8[6])::imm8[5:0]::Zeros{6};
    let imm : bits(datasize) = Replicate{datasize}(imm16);

</div>

###### Single-precision and double-precision

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a71e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a71e" />

</div>

###### Encoding for the Single-precision variant

Applies when `(op == '0')`

<div>

    FMOV  <Vd>.<T>, #<imm>

</div>

###### Encoding for the Double-precision variant

Applies when `(Q == '1' && op == '1')`

<div>

    FMOV  <Vd>.2D, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if cmode::op == ‘11111’ then
        // FMOV Dn,#imm is in main FP instruction set
        if Q == ‘0’ then EndOfDecode(Decode_UNDEF); end;
    end;
    let rd : integer = UInt(Rd);
    let datasize : integer{} = 64 << UInt(Q);
    let imm64 : bits(64) = AdvSIMDExpandImm(op, cmode, a::b::c::d::e::f::g::h);
    let imm : bits(datasize) = Replicate{datasize}(imm64);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fmov_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fmov_advsimd_t_option__4">​</a>

For the “Half-precision” variant: is an arrangement specifier, encoded in “Q”:

| **Q** | **\<T\>** |
|-------|-----------|
| `0`   | `4H`      |
| `1`   | `8H`      |

<a href="" id="isa_fmov_advsimd_t_option__8">​</a>

For the “Single-precision” variant: is an arrangement specifier, encoded in “Q”:

| **Q** | **\<T\>** |
|-------|-----------|
| `0`   | `2S`      |
| `1`   | `4S`      |

<!-- -->

\<imm\>  
<a href="" id="isa_fmov_advsimd_a_b_c_d_e_f_g_h__2">​</a>

Is a signed floating-point constant with 3-bit exponent and normalized 4 bits of precision, encoded in “a:b:c:d:e:f:g:h”. For details of the range of constants available and the encoding of `<imm>`, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#cjafafai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-4-Modified-immediate-constants-in-A64-floating-point-instructions?lang=en#cjafafai">Modified immediate constants in A64 floating-point instructions</a>.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    V{datasize}(rd) = imm;

</div>
