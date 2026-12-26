##### ​C6.2.473 SWPB, SWPAB, SWPALB,
SWPLB

##### C6.2.473 SWPB, SWPAB, SWPALB, SWPLB

Swap byte in memory

This instruction atomically loads an 8-bit byte from a memory location, and stores the value held in a register back to the same memory location. The value initially loaded from memory is returned in the destination register.

- If the destination register is not `WZR`, `SWPAB` and `SWPALB` load from memory with acquire semantics.
  - `SWPLB` and `SWPALB` store to memory with release semantics.
  - `SWPB` has neither acquire nor release semantics.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### Integer

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a259?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a259" />

</div>

###### Encoding for the SWPB variant

Applies when `(A == '0' && R == '0')`

<div>

    SWPB  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the SWPAB variant

Applies when `(A == '1' && R == '0')`

<div>

    SWPAB  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the SWPALB variant

Applies when `(A == '1' && R == '1')`

<div>

    SWPALB  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the SWPLB variant

Applies when `(A == '0' && R == '1')`

<div>

    SWPLB  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSE) then EndOfDecode(Decode_UNDEF); end;
    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let acquire : boolean = A == ‘1’ && Rt != ‘11111’;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_swpb_wsorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be stored, encoded in the “Rs” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_swpb_wtorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_swpb_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    var address : bits(64);
    var data : bits(8);
    var store_value : bits(8);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_SWP, acquire, release,
                                                           tagchecked, privileged, t, s);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    store_value = X{8}(s);
    // Irrelevant when not executing CAS
    let comparevalue : bits(8) = ARBITRARY : bits(8);
    data = MemAtomic{8}(address, comparevalue, store_value, accdesc);
    X{32}(t) = ZeroExtend{32}(data);

</div>
