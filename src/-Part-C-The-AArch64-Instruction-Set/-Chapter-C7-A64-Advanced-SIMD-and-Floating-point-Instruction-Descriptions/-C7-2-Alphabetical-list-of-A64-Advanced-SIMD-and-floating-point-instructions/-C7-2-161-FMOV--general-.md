##### ​C7.2.161
FMOV (general)

##### C7.2.161 FMOV (general)

Floating-point move to or from general-purpose register without conversion

This instruction transfers the contents of a SIMD&FP register to a general-purpose register, or the contents of a general-purpose register to a SIMD&FP register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b14c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b14c" />

</div>

###### Encoding for the Half-precision to 32-bit variant

(FEAT_FP16) Applies when `(sf == '0' && ftype == '11' && rmode == '00' && opcode == '110')`

<div>

    FMOV  <Wd>, <Hn>

</div>

###### Encoding for the Half-precision to 64-bit variant

(FEAT_FP16) Applies when `(sf == '1' && ftype == '11' && rmode == '00' && opcode == '110')`

<div>

    FMOV  <Xd>, <Hn>

</div>

###### Encoding for the 32-bit to half-precision variant

(FEAT_FP16) Applies when `(sf == '0' && ftype == '11' && rmode == '00' && opcode == '111')`

<div>

    FMOV  <Hd>, <Wn>

</div>

###### Encoding for the 32-bit to single-precision variant

(FEAT_FP) Applies when `(sf == '0' && ftype == '00' && rmode == '00' && opcode == '111')`

<div>

    FMOV  <Sd>, <Wn>

</div>

###### Encoding for the Single-precision to 32-bit variant

(FEAT_FP) Applies when `(sf == '0' && ftype == '00' && rmode == '00' && opcode == '110')`

<div>

    FMOV  <Wd>, <Sn>

</div>

###### Encoding for the 64-bit to half-precision variant

(FEAT_FP16) Applies when `(sf == '1' && ftype == '11' && rmode == '00' && opcode == '111')`

<div>

    FMOV  <Hd>, <Xn>

</div>

###### Encoding for the 64-bit to double-precision variant

(FEAT_FP) Applies when `(sf == '1' && ftype == '01' && rmode == '00' && opcode == '111')`

<div>

    FMOV  <Dd>, <Xn>

</div>

###### Encoding for the 64-bit to top half of 128-bit variant

(FEAT_FP) Applies when `(sf == '1' && ftype == '10' && rmode == '01' && opcode == '111')`

<div>

    FMOV  <Vd>.D[1], <Xn>

</div>

###### Encoding for the Double-precision to 64-bit variant

(FEAT_FP) Applies when `(sf == '1' && ftype == '01' && rmode == '00' && opcode == '110')`

<div>

    FMOV  <Xd>, <Dn>

</div>

###### Encoding for the Top half of 128-bit to 64-bit variant

(FEAT_FP) Applies when `(sf == '1' && ftype == '10' && rmode == '01' && opcode == '110')`

<div>

    FMOV  <Xd>, <Vn>.D[1]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘10’ && opcode[2:1]::rmode != ‘11 01’ then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘11’ && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let intsize : integer{} = 32 << UInt(sf);
    let fltsize : integer{} = if ftype == ‘10’ then 64 else 8 << UInt(ftype XOR ‘10’);
    let part : integer = UInt(rmode[0]);
    var op : FPConvOp;
    case opcode[2:1]::rmode of
        when ‘11 00’ =>        // FMOV
            if fltsize != 16 && fltsize != intsize then EndOfDecode(Decode_UNDEF); end;
            op = if opcode[0] == ‘1’ then FPConvOp_MOV_ItoF else FPConvOp_MOV_FtoI;
        when ‘11 01’ =>        // FMOV D[1]
            if intsize != 64 || ftype != ‘10’ then EndOfDecode(Decode_UNDEF); end;
            op = if opcode[0] == ‘1’ then FPConvOp_MOV_ItoF else FPConvOp_MOV_FtoI;
        otherwise =>
            unreachable;
    end;

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_fmov_float_gen_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Hn\>  
<a href="" id="isa_fmov_float_gen_hn__2">​</a>

Is the 16-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_fmov_float_gen_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Hd\>  
<a href="" id="isa_fmov_float_gen_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_fmov_float_gen_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Sd\>  
<a href="" id="isa_fmov_float_gen_sd">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_fmov_float_gen_sn">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_fmov_float_gen_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_fmov_float_gen_dd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vd\>  
<a href="" id="isa_fmov_float_gen_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_fmov_float_gen_dn">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_fmov_float_gen_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    var fltval : bits(fltsize);
    var intval : bits(intsize);
    case op of
        when FPConvOp_MOV_FtoI =>
            fltval = Vpart{fltsize}(n, part);
            X{intsize}(d) = ZeroExtend{intsize}(fltval);
        when FPConvOp_MOV_ItoF =>
            intval = X{intsize}(n);
            Vpart{fltsize}(d, part) = intval[fltsize-1:0];
        otherwise =>
            unreachable;
    end;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
