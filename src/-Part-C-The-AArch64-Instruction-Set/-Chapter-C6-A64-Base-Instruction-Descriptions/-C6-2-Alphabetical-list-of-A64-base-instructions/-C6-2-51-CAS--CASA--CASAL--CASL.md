##### ​C6.2.51 CAS, CASA, CASAL, CASL

##### C6.2.51 CAS, CASA, CASAL, CASL

Compare and swap word or doubleword in memory

This instruction reads a 32-bit word or 64-bit doubleword from memory, and compares it against the value held in a first register. If the comparison is equal, the value in a second register is written to memory. If the comparison is not equal, the architecture permits writing the value read from the location to memory. If the write is performed, the read and write occur atomically such that no other modification of the memory location can take place between the read and write.

- If the destination register is not one of `WZR` or `XZR`, `CASA` and `CASAL` load from memory with acquire semantics.
  - `CASL` and `CASAL` store to memory with release semantics.
  - `CAS` has neither acquire nor release semantics.

The architecture permits that the data read clears any exclusive monitors associated with that location, even if the compare subsequently fails.

If the instruction generates a synchronous Data Abort, the register which is compared and loaded, that is `<Ws>`, or `<Xs>`, is restored to the value held in the register before the instruction was executed.

For a `CAS` or `CASA` instruction, when `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>`, this signals to the memory system that an additional subsequent `CAS`, `CASA`, `CASAL`, or `CASL` access to the specified location is expected to occur in the near future in the absence of taking an exception or exceptional software conditions. The memory system can respond by taking actions that are expected to enable the subsequent `CAS`, `CASA`, `CASAL`, or `CASL` access to succeed when it does occur.

A code sequence starting with a `CAS` or `CASA` instruction for which `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>`, and ending with a subsequent `CAS`, `CASA`, `CASAL`, or `CASL` to the same location, exhibits the following properties for best performance when the location may be accessed concurrently, on one or more other PEs:

- The sequence does not contain any direct System register writes, address translation instructions, cache or TLB maintenance operations, exception producing instructions, exception returns, or `ISB` barriers.
- The execution of the sequence includes 32 or fewer instructions.
- The value provided in `<Ws>` or `<Xs>` of the first `CAS` or `CASA` is a value likely to result in the comparison failing. A failing comparison result may lead to better performance due to the hardware not performing a write to memory.

> #### Note
>
> For a `CAS` or `CASA` instruction, when `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>`, the value in memory is not modified, because the `CAS` or `CASA` either fails its compare or writes the same value back to memory.
>
> For performance reasons, Arm recommends that software not use a `CAS` or `CASA` instruction when `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>` in a routine that includes a subsequent `CAS`, `CASA`, `CASAL`, or `CASL` for any of the following purposes:
>
> - To load the value that will be compared to conditionally determine whether or not to execute the subsequent `CAS`, `CASA`, `CASAL`, or `CASL`.
> - As a form of prefetch executed between the instruction loading the value that will be compared and the subsequent compare instruction that conditionally determines whether or not to execute the subsequent `CAS`, `CASA`, `CASAL`, or `CASL`.
>
> This guidance does not apply when `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>` for a `CAS` or `CASA` instruction and the compare between the `CAS` or `CASA` and the subsequent `CAS`, `CASA`, `CASAL`, or `CASL` is intended to detect an exceptional software condition such that the result of the compare does not prevent the subsequent `CAS`, `CASA`, `CASAL`, or `CASL` from executing under normal operating conditions.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### No offset

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad8c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad8c" />

</div>

###### Encoding for the 32-bit CAS variant

Applies when `(size == '10' && A == '0' && R == '0')`

<div>

    CAS  <Ws>, <Wt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 32-bit CASA variant

Applies when `(size == '10' && A == '1' && R == '0')`

<div>

    CASA  <Ws>, <Wt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 32-bit CASAL variant

Applies when `(size == '10' && A == '1' && R == '1')`

<div>

    CASAL  <Ws>, <Wt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 32-bit CASL variant

Applies when `(size == '10' && A == '0' && R == '1')`

<div>

    CASL  <Ws>, <Wt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit CAS variant

Applies when `(size == '11' && A == '0' && R == '0')`

<div>

    CAS  <Xs>, <Xt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit CASA variant

Applies when `(size == '11' && A == '1' && R == '0')`

<div>

    CASA  <Xs>, <Xt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit CASAL variant

Applies when `(size == '11' && A == '1' && R == '1')`

<div>

    CASAL  <Xs>, <Xt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit CASL variant

Applies when `(size == '11' && A == '0' && R == '1')`

<div>

    CASL  <Xs>, <Xt>, [<Xn|SP>{, #0}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSE) then EndOfDecode(Decode_UNDEF); end;
    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 8 << UInt(size);
    let regsize : integer{} = if datasize == 64 then 64 else 32;
    let acquire : boolean = A == ‘1’ && s != 31;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_cas_wsorwzr__3">​</a>

Is the 32-bit name of the general-purpose register to be compared and loaded, encoded in the “Rs” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_cas_wtorwzr__3">​</a>

Is the 32-bit name of the general-purpose register to be conditionally stored, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_cas_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_cas_xsorxzr__4">​</a>

Is the 64-bit name of the general-purpose register to be compared and loaded, encoded in the “Rs” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_cas_xtorxzr__10">​</a>

Is the 64-bit name of the general-purpose register to be conditionally stored, encoded in the “Rt” field.

###### Operation

<div>

    var address : bits(64);
    var comparevalue : bits(datasize);
    var newvalue : bits(datasize);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_CAS, acquire, release,
                                                           tagchecked, privileged, t, s);
    comparevalue = X{datasize}(s);
    newvalue = X{datasize}(t);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    let data : bits(datasize) = MemAtomic{datasize}(address, comparevalue, newvalue, accdesc);
    X{regsize}(s) = ZeroExtend{regsize}(data);

</div>
