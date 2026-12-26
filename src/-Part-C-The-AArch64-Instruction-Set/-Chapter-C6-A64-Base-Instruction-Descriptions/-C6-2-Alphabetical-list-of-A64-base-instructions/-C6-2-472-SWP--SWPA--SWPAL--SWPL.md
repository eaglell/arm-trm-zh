##### ​C6.2.472 SWP, SWPA, SWPAL, SWPL

##### C6.2.472 SWP, SWPA, SWPAL, SWPL

Swap word or doubleword in memory

This instruction atomically loads a 32-bit word or 64-bit doubleword from a memory location, and stores the value held in a register back to the same memory location. The value initially loaded from memory is returned in the destination register.

- If the destination register is not one of `WZR` or `XZR`, `SWPA` and `SWPAL` load from memory with acquire semantics.
  - `SWPL` and `SWPAL` store to memory with release semantics.
  - `SWP` has neither acquire nor release semantics.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### Integer

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a32c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a32c" />

</div>

###### Encoding for the 32-bit SWP variant

Applies when `(size == '10' && A == '0' && R == '0')`

<div>

    SWP  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit SWPA variant

Applies when `(size == '10' && A == '1' && R == '0')`

<div>

    SWPA  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit SWPAL variant

Applies when `(size == '10' && A == '1' && R == '1')`

<div>

    SWPAL  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit SWPL variant

Applies when `(size == '10' && A == '0' && R == '1')`

<div>

    SWPL  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit SWP variant

Applies when `(size == '11' && A == '0' && R == '0')`

<div>

    SWP  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit SWPA variant

Applies when `(size == '11' && A == '1' && R == '0')`

<div>

    SWPA  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit SWPAL variant

Applies when `(size == '11' && A == '1' && R == '1')`

<div>

    SWPAL  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit SWPL variant

Applies when `(size == '11' && A == '0' && R == '1')`

<div>

    SWPL  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSE) then EndOfDecode(Decode_UNDEF); end;
    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 8 << UInt(size);
    let regsize : integer{} = if datasize == 64 then 64 else 32;
    let acquire : boolean = A == ‘1’ && Rt != ‘11111’;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_swp_wsorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be stored, encoded in the “Rs” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_swp_wtorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_swp_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_swp_xsorxzr">​</a>

Is the 64-bit name of the general-purpose register to be stored, encoded in the “Rs” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_swp_xtorxzr__8">​</a>

Is the 64-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

###### Operation

<div>

    var address : bits(64);
    var data : bits(datasize);
    var store_value : bits(datasize);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_SWP, acquire, release,
                                                           tagchecked, privileged, t, s);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    store_value = X{datasize}(s);
    // Irrelevant when not executing CAS
    let comparevalue : bits(datasize) = ARBITRARY : bits(datasize);
    data = MemAtomic{datasize}(address, comparevalue, store_value, accdesc);
    X{regsize}(t) = ZeroExtend{regsize}(data);

</div>
