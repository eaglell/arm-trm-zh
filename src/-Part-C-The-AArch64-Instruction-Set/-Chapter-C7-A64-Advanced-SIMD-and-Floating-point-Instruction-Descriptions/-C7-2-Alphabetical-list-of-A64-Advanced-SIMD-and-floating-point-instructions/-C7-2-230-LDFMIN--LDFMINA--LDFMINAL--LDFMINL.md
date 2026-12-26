##### ​C7.2.230 LDFMIN, LDFMINA, LDFMINAL,
LDFMINL

##### C7.2.230 LDFMIN, LDFMINA, LDFMINAL, LDFMINL

Atomic floating-point minimum

This instruction atomically loads a 16-bit, 32-bit, or 64-bit value from memory, calculates the floating-point minimum with the value held in a register, and stores the result back to memory. The value initially loaded from memory is returned in the destination register.

- `LDFMINA` and `LDFMINAL` load from memory with acquire semantics.
- `LDFMINL` and `LDFMINAL` store to memory with release semantics.
- `LDFMIN` has neither acquire nor release semantics.

This instruction:

- Disables alternative floating-point behaviors, as if <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.AH is 0.
- Generates only the default NaN, as if <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.DN is 1.
- Does not modify the cumulative <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> exception bits (IDC, IXC, UFC, OFC, DZC, and IOC).
- Disables trapped floating-point exceptions, as if the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a> trap enable bits (IDE, IXE, UFE, OFE, DZE, and IOE) are all zero.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

This instruction is legal in Streaming SVE mode.

###### Floating-point

###### (FEAT_LSFE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0d1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0d1" />

</div>

###### Encoding for the Half-precision no memory ordering variant

Applies when `(size == '01' && A == '0' && R == '0')`

<div>

    LDFMIN  <Hs>, <Ht>, [<Xn|SP>]

</div>

###### Encoding for the Half-precision acquire variant

Applies when `(size == '01' && A == '1' && R == '0')`

<div>

    LDFMINA  <Hs>, <Ht>, [<Xn|SP>]

</div>

###### Encoding for the Half-precision acquire-release variant

Applies when `(size == '01' && A == '1' && R == '1')`

<div>

    LDFMINAL  <Hs>, <Ht>, [<Xn|SP>]

</div>

###### Encoding for the Half-precision release variant

Applies when `(size == '01' && A == '0' && R == '1')`

<div>

    LDFMINL  <Hs>, <Ht>, [<Xn|SP>]

</div>

###### Encoding for the Single-precision no memory ordering variant

Applies when `(size == '10' && A == '0' && R == '0')`

<div>

    LDFMIN  <Ss>, <St>, [<Xn|SP>]

</div>

###### Encoding for the Single-precision acquire variant

Applies when `(size == '10' && A == '1' && R == '0')`

<div>

    LDFMINA  <Ss>, <St>, [<Xn|SP>]

</div>

###### Encoding for the Single-precision acquire-release variant

Applies when `(size == '10' && A == '1' && R == '1')`

<div>

    LDFMINAL  <Ss>, <St>, [<Xn|SP>]

</div>

###### Encoding for the Single-precision release variant

Applies when `(size == '10' && A == '0' && R == '1')`

<div>

    LDFMINL  <Ss>, <St>, [<Xn|SP>]

</div>

###### Encoding for the Double-precision no memory ordering variant

Applies when `(size == '11' && A == '0' && R == '0')`

<div>

    LDFMIN  <Ds>, <Dt>, [<Xn|SP>]

</div>

###### Encoding for the Double-precision acquire variant

Applies when `(size == '11' && A == '1' && R == '0')`

<div>

    LDFMINA  <Ds>, <Dt>, [<Xn|SP>]

</div>

###### Encoding for the Double-precision acquire-release variant

Applies when `(size == '11' && A == '1' && R == '1')`

<div>

    LDFMINAL  <Ds>, <Dt>, [<Xn|SP>]

</div>

###### Encoding for the Double-precision release variant

Applies when `(size == '11' && A == '0' && R == '1')`

<div>

    LDFMINL  <Ds>, <Dt>, [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSFE) then EndOfDecode(Decode_UNDEF); end;
    let t : integer = UInt(Rt);
    let n : integer = UInt(Rn);
    let s : integer = UInt(Rs);
    let datasize : integer{} = 8 << UInt(size);
    let acquire : boolean = A == ‘1’;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Hs\>  
<a href="" id="isa_ldfmin_fpfar_hs">​</a>

Is the 16-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Ht\>  
<a href="" id="isa_ldfmin_fpfar_ht">​</a>

Is the 16-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldfmin_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Ss\>  
<a href="" id="isa_ldfmin_fpfar_ss">​</a>

Is the 32-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<St\>  
<a href="" id="isa_ldfmin_fpfar_st">​</a>

Is the 32-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Ds\>  
<a href="" id="isa_ldfmin_fpfar_ds">​</a>

Is the 64-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Dt\>  
<a href="" id="isa_ldfmin_fpfar_dt">​</a>

Is the 64-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    var address : bits(64);
    var value : bits(datasize);
    var data : bits(datasize);
    let accdesc : AccessDescriptor = CreateAccDescFPAtomicOp(MemAtomicOp_FPMIN, acquire,
                                                             release, tagchecked);
    value = V{datasize}(s);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    // Irrelevant when not executing CAS
    let comparevalue : bits(datasize) = ARBITRARY : bits(datasize);
    data = MemAtomic{datasize}(address, comparevalue, value, accdesc);
    V{datasize}(t) = data;

</div>
