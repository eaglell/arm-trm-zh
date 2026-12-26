##### ​C6.2.474 SWPH, SWPAH, SWPALH,
SWPLH

##### C6.2.474 SWPH, SWPAH, SWPALH, SWPLH

Swap halfword in memory

This instruction atomically loads a 16-bit halfword from a memory location, and stores the value held in a register back to the same memory location. The value initially loaded from memory is returned in the destination register.

- If the destination register is not `WZR`, `SWPAH` and `SWPALH` load from memory with acquire semantics.
  - `SWPLH` and `SWPALH` store to memory with release semantics.
  - `SWPH` has neither acquire nor release semantics.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### Integer

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab8b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab8b" />

</div>

###### Encoding for the SWPH variant

Applies when `(A == '0' && R == '0')`

<div>

    SWPH  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the SWPAH variant

Applies when `(A == '1' && R == '0')`

<div>

    SWPAH  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the SWPALH variant

Applies when `(A == '1' && R == '1')`

<div>

    SWPALH  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the SWPLH variant

Applies when `(A == '0' && R == '1')`

<div>

    SWPLH  <Ws>, <Wt>, [<Xn|SP>]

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
<a href="" id="isa_swph_wsorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be stored, encoded in the “Rs” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_swph_wtorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_swph_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    var address : bits(64);
    var data : bits(16);
    var store_value : bits(16);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_SWP, acquire, release,
                                                           tagchecked, privileged, t, s);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    store_value = X{16}(s);
    // Irrelevant when not executing CAS
    let comparevalue : bits(16) = ARBITRARY : bits(16);
    data = MemAtomic{16}(address, comparevalue, store_value, accdesc);
    X{32}(t) = ZeroExtend{32}(data);

</div>
