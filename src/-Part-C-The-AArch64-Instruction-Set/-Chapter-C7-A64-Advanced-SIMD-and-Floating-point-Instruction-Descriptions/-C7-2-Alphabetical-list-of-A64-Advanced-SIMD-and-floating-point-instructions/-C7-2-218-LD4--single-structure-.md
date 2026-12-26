##### ​C7.2.218
LD4 (single structure)

##### C7.2.218 LD4 (single structure)

Load single 4-element structure to one lane of four registers

This instruction loads a 4-element structure from memory and writes the result to the corresponding elements of the four SIMD&FP registers without affecting the other bits of the registers.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-218-LD4--single-structure-?lang=en#isa_ld4_advsimd_sngl_iclass_no_offset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-218-LD4--single-structure-?lang=en#isa_ld4_advsimd_sngl_iclass_no_offset">No offset</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-218-LD4--single-structure-?lang=en#isa_ld4_advsimd_sngl_iclass_post_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-218-LD4--single-structure-?lang=en#isa_ld4_advsimd_sngl_iclass_post_index">Post-index</a>

###### No offset

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0b6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0b6" />

</div>

###### Encoding for the 8-bit variant

Applies when `(opcode == '001')`

<div>

    LD4  { <Vt>.B, <Vt2>.B, <Vt3>.B, <Vt4>.B }[<index>], [<Xn|SP>]

</div>

###### Encoding for the 16-bit variant

Applies when `(opcode == '011' && size == 'x0')`

<div>

    LD4  { <Vt>.H, <Vt2>.H, <Vt3>.H, <Vt4>.H }[<index>], [<Xn|SP>]

</div>

###### Encoding for the 32-bit variant

Applies when `(opcode == '101' && size == '00')`

<div>

    LD4  { <Vt>.S, <Vt2>.S, <Vt3>.S, <Vt4>.S }[<index>], [<Xn|SP>]

</div>

###### Encoding for the 64-bit variant

Applies when `(opcode == '101' && S == '0' && size == '01')`

<div>

    LD4  { <Vt>.D, <Vt2>.D, <Vt3>.D, <Vt4>.D }[<index>], [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    var t : integer = UInt(Rt);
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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e49?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e49" />

</div>

###### Encoding for the 8-bit, immediate offset variant

Applies when `(Rm == '11111' && opcode == '001')`

<div>

    LD4  { <Vt>.B, <Vt2>.B, <Vt3>.B, <Vt4>.B }[<index>], [<Xn|SP>], #4

</div>

###### Encoding for the 8-bit, register offset variant

Applies when `(Rm != '11111' && opcode == '001')`

<div>

    LD4  { <Vt>.B, <Vt2>.B, <Vt3>.B, <Vt4>.B }[<index>], [<Xn|SP>], <Xm>

</div>

###### Encoding for the 16-bit, immediate offset variant

Applies when `(Rm == '11111' && opcode == '011' && size == 'x0')`

<div>

    LD4  { <Vt>.H, <Vt2>.H, <Vt3>.H, <Vt4>.H }[<index>], [<Xn|SP>], #8

</div>

###### Encoding for the 16-bit, register offset variant

Applies when `(Rm != '11111' && opcode == '011' && size == 'x0')`

<div>

    LD4  { <Vt>.H, <Vt2>.H, <Vt3>.H, <Vt4>.H }[<index>], [<Xn|SP>], <Xm>

</div>

###### Encoding for the 32-bit, immediate offset variant

Applies when `(Rm == '11111' && opcode == '101' && size == '00')`

<div>

    LD4  { <Vt>.S, <Vt2>.S, <Vt3>.S, <Vt4>.S }[<index>], [<Xn|SP>], #16

</div>

###### Encoding for the 32-bit, register offset variant

Applies when `(Rm != '11111' && opcode == '101' && size == '00')`

<div>

    LD4  { <Vt>.S, <Vt2>.S, <Vt3>.S, <Vt4>.S }[<index>], [<Xn|SP>], <Xm>

</div>

###### Encoding for the 64-bit, immediate offset variant

Applies when `(Rm == '11111' && opcode == '101' && S == '0' && size == '01')`

<div>

    LD4  { <Vt>.D, <Vt2>.D, <Vt3>.D, <Vt4>.D }[<index>], [<Xn|SP>], #32

</div>

###### Encoding for the 64-bit, register offset variant

Applies when `(Rm != '11111' && opcode == '101' && S == '0' && size == '01')`

<div>

    LD4  { <Vt>.D, <Vt2>.D, <Vt3>.D, <Vt4>.D }[<index>], [<Xn|SP>], <Xm>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    var t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = TRUE;
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = wback || n != 31;

</div>

###### Assembler Symbols

\<Vt\>  
<a href="" id="isa_ld4_advsimd_sngl_vt">​</a>

Is the name of the first or only SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Vt2\>  
<a href="" id="isa_ld4_advsimd_sngl_vt2">​</a>

Is the name of the second SIMD&FP register to be transferred, encoded as “Rt” plus 1 modulo 32.

<!-- -->

\<Vt3\>  
<a href="" id="isa_ld4_advsimd_sngl_vt3">​</a>

Is the name of the third SIMD&FP register to be transferred, encoded as “Rt” plus 2 modulo 32.

<!-- -->

\<Vt4\>  
<a href="" id="isa_ld4_advsimd_sngl_vt4">​</a>

Is the name of the fourth SIMD&FP register to be transferred, encoded as “Rt” plus 3 modulo 32.

<!-- -->

\<index\>  
<a href="" id="isa_ld4_advsimd_sngl_index">​</a>

For the “8-bit”, “8-bit, immediate offset”, and “8-bit, register offset” variants: is the element index, encoded in “Q:S:size”.

<a href="" id="isa_ld4_advsimd_sngl_index__2">​</a>

For the “16-bit”, “16-bit, immediate offset”, and “16-bit, register offset” variants: is the element index, encoded in “Q:S:size\<1\>”.

<a href="" id="isa_ld4_advsimd_sngl_index__3">​</a>

For the “32-bit”, “32-bit, immediate offset”, and “32-bit, register offset” variants: is the element index, encoded in “Q:S”.

<a href="" id="isa_ld4_advsimd_sngl_index__4">​</a>

For the “64-bit”, “64-bit, immediate offset”, and “64-bit, register offset” variants: is the element index, encoded in “Q”.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ld4_advsimd_sngl_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_ld4_advsimd_sngl_xm__2">​</a>

Is the 64-bit name of the general-purpose post-index register, excluding XZR, encoded in the “Rm” field.

###### Shared Decode

<div>

    var scale : bits(2) = opcode[2:1];
    let selem : integer = UInt(opcode[0]::R) + 1;
    var replicate : boolean = FALSE;
    var index : integer;
    case scale of
        when ‘11’ =>
            // load and replicate
            if L == ‘0’ || S == ‘1’ then EndOfDecode(Decode_UNDEF); end;
            scale = size;
            replicate = TRUE;
        when ‘00’ =>
            index = UInt(Q::S::size);     // B[0-15]
        when ‘01’ =>
            if size[0] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
            index = UInt(Q::S::size[1]);  // H[0-7]
        when ‘10’ =>
            if size[1] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
            if size[0] == ‘0’ then
                index = UInt(Q::S);       // S[0-3]
            else
                if S == ‘1’ then EndOfDecode(Decode_UNDEF); end;
                index = UInt(Q);          // D[0-1]
                scale = ‘11’;
            end;
    end;
    let datasize : integer{} = 64 << UInt(Q);
    let esize : integer{} = 8 << UInt(scale);

</div>

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    var address : bits(64);
    var eaddr : bits(64);
    var rval : bits(128);
    var element : bits(esize);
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
    if replicate then
        // load and replicate to all elements
        for s = 0 to selem - 1 do
            eaddr = AddressIncrement(address, offs, accdesc);
            element = Mem{esize}(eaddr, accdesc);
            // replicate to fill 128- or 64-bit register
            V{datasize}(t) = Replicate{datasize}(element);
            offs = offs + ebytes;
            t = (t + 1) MOD 32;
        end;
    else
        // load/store one element per register
        for s = 0 to selem - 1 do
            rval = V{128}(t);
            eaddr = AddressIncrement(address, offs, accdesc);
            element = Mem{esize}(eaddr, accdesc);
            rval = SetElem{128, esize}(rval, index, element);
            V{128}(t) = rval;
            offs = offs + ebytes;
            t = (t + 1) MOD 32;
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
