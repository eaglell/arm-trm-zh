##### ​C7.2.208
LD1 (multiple structures)

##### C7.2.208 LD1 (multiple structures)

Load multiple single-element structures to one, two, three, or four registers

This instruction loads multiple single-element structures from memory and writes the result to one, two, three, or four SIMD&FP registers.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-208-LD1--multiple-structures-?lang=en#isa_ld1_advsimd_mult_iclass_no_offset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-208-LD1--multiple-structures-?lang=en#isa_ld1_advsimd_mult_iclass_no_offset">No offset</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-208-LD1--multiple-structures-?lang=en#isa_ld1_advsimd_mult_iclass_post_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-208-LD1--multiple-structures-?lang=en#isa_ld1_advsimd_mult_iclass_post_index">Post-index</a>

###### No offset

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a26a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a26a" />

</div>

###### Encoding for the One register variant

Applies when `(opcode == '0111')`

<div>

    LD1  { <Vt>.<T> }, [<Xn|SP>]

</div>

###### Encoding for the Two registers variant

Applies when `(opcode == '1010')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T> }, [<Xn|SP>]

</div>

###### Encoding for the Three registers variant

Applies when `(opcode == '0110')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T> }, [<Xn|SP>]

</div>

###### Encoding for the Four registers variant

Applies when `(opcode == '0010')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T>, <Vt4>.<T> }, [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = ARBITRARY : integer;
    let wback : boolean = FALSE;
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = wback || n != 31;

</div>

###### Post-index

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a10d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a10d" />

</div>

###### Encoding for the One register, immediate offset variant

Applies when `(Rm == '11111' && opcode == '0111')`

<div>

    LD1  { <Vt>.<T> }, [<Xn|SP>], <imm>

</div>

###### Encoding for the One register, register offset variant

Applies when `(Rm != '11111' && opcode == '0111')`

<div>

    LD1  { <Vt>.<T> }, [<Xn|SP>], <Xm>

</div>

###### Encoding for the Two registers, immediate offset variant

Applies when `(Rm == '11111' && opcode == '1010')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T> }, [<Xn|SP>], <imm>

</div>

###### Encoding for the Two registers, register offset variant

Applies when `(Rm != '11111' && opcode == '1010')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T> }, [<Xn|SP>], <Xm>

</div>

###### Encoding for the Three registers, immediate offset variant

Applies when `(Rm == '11111' && opcode == '0110')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T> }, [<Xn|SP>], <imm>

</div>

###### Encoding for the Three registers, register offset variant

Applies when `(Rm != '11111' && opcode == '0110')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T> }, [<Xn|SP>], <Xm>

</div>

###### Encoding for the Four registers, immediate offset variant

Applies when `(Rm == '11111' && opcode == '0010')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T>, <Vt4>.<T> }, [<Xn|SP>], <imm>

</div>

###### Encoding for the Four registers, register offset variant

Applies when `(Rm != '11111' && opcode == '0010')`

<div>

    LD1  { <Vt>.<T>, <Vt2>.<T>, <Vt3>.<T>, <Vt4>.<T> }, [<Xn|SP>], <Xm>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = TRUE;
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = wback || n != 31;

</div>

###### Assembler Symbols

\<Vt\>  
<a href="" id="isa_ld1_advsimd_mult_vt">​</a>

Is the name of the first or only SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<T\>  
<a href="" id="isa_ld1_advsimd_mult_t_option__2">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<T\>** |
|----------|-------|-----------|
| `00`     | `0`   | `8B`      |
| `00`     | `1`   | `16B`     |
| `01`     | `0`   | `4H`      |
| `01`     | `1`   | `8H`      |
| `10`     | `0`   | `2S`      |
| `10`     | `1`   | `4S`      |
| `11`     | `0`   | `1D`      |
| `11`     | `1`   | `2D`      |

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ld1_advsimd_mult_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Vt2\>  
<a href="" id="isa_ld1_advsimd_mult_vt2">​</a>

Is the name of the second SIMD&FP register to be transferred, encoded as “Rt” plus 1 modulo 32.

<!-- -->

\<Vt3\>  
<a href="" id="isa_ld1_advsimd_mult_vt3">​</a>

Is the name of the third SIMD&FP register to be transferred, encoded as “Rt” plus 2 modulo 32.

<!-- -->

\<Vt4\>  
<a href="" id="isa_ld1_advsimd_mult_vt4">​</a>

Is the name of the fourth SIMD&FP register to be transferred, encoded as “Rt” plus 3 modulo 32.

<!-- -->

\<imm\>  
<a href="" id="isa_ld1_advsimd_mult_imm_option__5">​</a>

For the “One register, immediate offset” variant: is the post-index immediate offset, encoded in “Q”:

| **Q** | **\<imm\>** |
|-------|-------------|
| `0`   | `#8`        |
| `1`   | `#16`       |

<a href="" id="isa_ld1_advsimd_mult_imm_option__6">​</a>

For the “Two registers, immediate offset” variant: is the post-index immediate offset, encoded in “Q”:

| **Q** | **\<imm\>** |
|-------|-------------|
| `0`   | `#16`       |
| `1`   | `#32`       |

<a href="" id="isa_ld1_advsimd_mult_imm_option__3">​</a>

For the “Three registers, immediate offset” variant: is the post-index immediate offset, encoded in “Q”:

| **Q** | **\<imm\>** |
|-------|-------------|
| `0`   | `#24`       |
| `1`   | `#48`       |

<a href="" id="isa_ld1_advsimd_mult_imm_option">​</a>

For the “Four registers, immediate offset” variant: is the post-index immediate offset, encoded in “Q”:

| **Q** | **\<imm\>** |
|-------|-------------|
| `0`   | `#32`       |
| `1`   | `#64`       |

<!-- -->

\<Xm\>  
<a href="" id="isa_ld1_advsimd_mult_xm__2">​</a>

Is the 64-bit name of the general-purpose post-index register, excluding XZR, encoded in the “Rm” field.

###### Shared Decode

<div>

    let datasize : integer{} = 64 << UInt(Q);
    let esize : integer{} = 8 << UInt(size);
    let elements : integer{} = datasize DIV esize;
    var rpt : integer;                 // number of iterations
    let selem : integer = 1;           // structure elements
    case opcode of
        when ‘0010’ => rpt = 4;    // LD/ST1 (4 registers)
        when ‘0110’ => rpt = 3;    // LD/ST1 (3 registers)
        when ‘1010’ => rpt = 2;    // LD/ST1 (2 registers)
        when ‘0111’ => rpt = 1;    // LD/ST1 (1 register)
        otherwise => EndOfDecode(Decode_UNDEF);
    end;

</div>

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    var address : bits(64);
    var eaddr : bits(64);
    var rval : bits(datasize);
    var tt : integer;
    var offs : bits(64) = Zeros{64};
    let ebytes : integer{} = esize DIV 8;
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal,
                                                        tagchecked, privileged);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    for r = 0 to rpt - 1 do
        for e = 0 to elements - 1 do
            tt = (t + r) MOD 32;
            for s = 0 to selem - 1 do
                rval = V{datasize}(tt);
                eaddr = AddressIncrement(address, offs, accdesc);
                let element : bits(esize) = Mem{esize}(eaddr, accdesc);
                rval = SetElem{datasize, esize}(rval, e, element);
                V{datasize}(tt) = rval;
                offs = offs + ebytes;
                tt = (tt + 1) MOD 32;
            end;
        end;
    end;
    if wback then
        if m != 31 then
            offs = X{64}(m);
        end;
        address = AddressAdd(address, offs, accdesc);
        if n == 31 then
            SP{64}() = address;
        else
            X{64}(n) = address;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
