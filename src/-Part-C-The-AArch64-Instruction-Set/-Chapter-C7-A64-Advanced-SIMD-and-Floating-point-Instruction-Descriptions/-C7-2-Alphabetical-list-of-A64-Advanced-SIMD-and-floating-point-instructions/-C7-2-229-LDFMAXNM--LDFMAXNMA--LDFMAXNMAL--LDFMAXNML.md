##### ​C7.2.229
LDFMAXNM, LDFMAXNMA, LDFMAXNMAL, LDFMAXNML

##### C7.2.229 LDFMAXNM, LDFMAXNMA, LDFMAXNMAL, LDFMAXNML

Atomic floating-point maximum number

This instruction atomically loads a 16-bit, 32-bit, or 64-bit value from memory, calculates the floating-point maximum number with the value held in a register, and stores the result back to memory. The value initially loaded from memory is returned in the destination register.

- `LDFMAXNMA` and `LDFMAXNMAL` load from memory with acquire semantics.
- `LDFMAXNML` and `LDFMAXNMAL` store to memory with release semantics.
- `LDFMAXNM` has neither acquire nor release semantics.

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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e21?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e21" />

</div>

###### Encoding for the Half-precision no memory ordering variant

Applies when `(size == '01' && A == '0' && R == '0')`

<div>

    LDFMAXNM  <Hs>, <Ht>, [<Xn|SP>]

</div>

###### Encoding for the Half-precision acquire variant

Applies when `(size == '01' && A == '1' && R == '0')`

<div>

    LDFMAXNMA  <Hs>, <Ht>, [<Xn|SP>]

</div>

###### Encoding for the Half-precision acquire-release variant

Applies when `(size == '01' && A == '1' && R == '1')`

<div>

    LDFMAXNMAL  <Hs>, <Ht>, [<Xn|SP>]

</div>

###### Encoding for the Half-precision release variant

Applies when `(size == '01' && A == '0' && R == '1')`

<div>

    LDFMAXNML  <Hs>, <Ht>, [<Xn|SP>]

</div>

###### Encoding for the Single-precision no memory ordering variant

Applies when `(size == '10' && A == '0' && R == '0')`

<div>

    LDFMAXNM  <Ss>, <St>, [<Xn|SP>]

</div>

###### Encoding for the Single-precision acquire variant

Applies when `(size == '10' && A == '1' && R == '0')`

<div>

    LDFMAXNMA  <Ss>, <St>, [<Xn|SP>]

</div>

###### Encoding for the Single-precision acquire-release variant

Applies when `(size == '10' && A == '1' && R == '1')`

<div>

    LDFMAXNMAL  <Ss>, <St>, [<Xn|SP>]

</div>

###### Encoding for the Single-precision release variant

Applies when `(size == '10' && A == '0' && R == '1')`

<div>

    LDFMAXNML  <Ss>, <St>, [<Xn|SP>]

</div>

###### Encoding for the Double-precision no memory ordering variant

Applies when `(size == '11' && A == '0' && R == '0')`

<div>

    LDFMAXNM  <Ds>, <Dt>, [<Xn|SP>]

</div>

###### Encoding for the Double-precision acquire variant

Applies when `(size == '11' && A == '1' && R == '0')`

<div>

    LDFMAXNMA  <Ds>, <Dt>, [<Xn|SP>]

</div>

###### Encoding for the Double-precision acquire-release variant

Applies when `(size == '11' && A == '1' && R == '1')`

<div>

    LDFMAXNMAL  <Ds>, <Dt>, [<Xn|SP>]

</div>

###### Encoding for the Double-precision release variant

Applies when `(size == '11' && A == '0' && R == '1')`

<div>

    LDFMAXNML  <Ds>, <Dt>, [<Xn|SP>]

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
<a href="" id="isa_ldfmaxnm_fpfar_hs">​</a>

Is the 16-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Ht\>  
<a href="" id="isa_ldfmaxnm_fpfar_ht">​</a>

Is the 16-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldfmaxnm_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Ss\>  
<a href="" id="isa_ldfmaxnm_fpfar_ss">​</a>

Is the 32-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<St\>  
<a href="" id="isa_ldfmaxnm_fpfar_st">​</a>

Is the 32-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Ds\>  
<a href="" id="isa_ldfmaxnm_fpfar_ds">​</a>

Is the 64-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Dt\>  
<a href="" id="isa_ldfmaxnm_fpfar_dt">​</a>

Is the 64-bit name of the SIMD&FP register to be loaded, encoded in the “Rt” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    var address : bits(64);
    var value : bits(datasize);
    var data : bits(datasize);
    let accdesc : AccessDescriptor = CreateAccDescFPAtomicOp(MemAtomicOp_FPMAXNM, acquire,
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
