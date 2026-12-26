##### ​C6.2.53 CASH, CASAH, CASALH, CASLH

##### C6.2.53 CASH, CASAH, CASALH, CASLH

Compare and swap halfword in memory

This instruction reads a 16-bit halfword from memory, and compares it against the value held in a first register. If the comparison is equal, the value in a second register is written to memory. If the comparison is not equal, the architecture permits writing the value read from the location to memory. If the write is performed, the read and write occur atomically such that no other modification of the memory location can take place between the read and write.

- If the destination register is not `WZR`, `CASAH` and `CASALH` load from memory with acquire semantics.
  - `CASLH` and `CASALH` store to memory with release semantics.
  - `CASH` has neither acquire nor release semantics.

The architecture permits that the data read clears any exclusive monitors associated with that location, even if the compare subsequently fails.

If the instruction generates a synchronous Data Abort, the register which is compared and loaded, that is `<Ws>`, is restored to the values held in the register before the instruction was executed.

For a `CASH` or `CASAH` instruction, when `<Ws>` specifies the same register as `<Wt>`, this signals to the memory system that an additional subsequent `CASH`, `CASAH`, `CASALH`, or `CASLH` access to the specified location is expected to occur in the near future in the absence of taking an exception or exceptional software conditions. The memory system can respond by taking actions that are expected to enable the subsequent `CASH`, `CASAH`, `CASALH`, or `CASLH` access to succeed when it does occur.

A code sequence starting with a `CASH` or `CASAH` instruction for which `<Ws>` specifies the same register as `<Wt>`, and ending with a subsequent `CASH`, `CASAH`, `CASALH`, or `CASLH` to the same location, exhibits the following properties for best performance when the location may be accessed concurrently, on one or more other PEs:

- The sequence does not contain any direct System register writes, address translation instructions, cache or TLB maintenance operations, exception producing instructions, exception returns, or `ISB` barriers.
- The execution of the sequence includes 32 or fewer instructions.
- The value provided in `<Ws>` of the first `CASH` or `CASAH` is a value likely to result in the comparison failing. A failing comparison result may lead to better performance due to the hardware not performing a write to memory.

> #### Note
>
> For a `CASH` or `CASAH` instruction, when `<Ws>` specifies the same register as `<Wt>`, the value in memory is not modified, because the `CASH` or `CASAH` either fails its compare or writes the same value back to memory.
>
> For performance reasons, Arm recommends that software not use a `CASH` or `CASAH` instruction when `<Ws>` specifies the same register as `<Wt>` in a routine that includes a subsequent `CASH`, `CASAH`, `CASALH`, or `CASLH` for any of the following purposes:
>
> - To load the value that will be compared to conditionally determine whether or not to execute the subsequent `CASH`, `CASAH`, `CASALH`, or `CASLH`.
> - As a form of prefetch executed between the instruction loading the value that will be compared and the subsequent compare instruction that conditionally determines whether or not to execute the subsequent `CASH`, `CASAH`, `CASALH`, or `CASLH`.
>
> This guidance does not apply when `<Ws>` specifies the same register as `<Wt>` for a `CASH` or `CASAH` instruction and the compare between the `CASH` or `CASAH` and the subsequent `CASH`, `CASAH`, `CASALH`, or `CASLH` is intended to detect an exceptional software condition such that the result of the compare does not prevent the subsequent `CASH`, `CASAH`, `CASALH`, or `CASLH` from executing under normal operating conditions.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### No offset

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b13c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b13c" />

</div>

###### Encoding for the CASH variant

Applies when `(A == '0' && R == '0')`

<div>

    CASH  <Ws>, <Wt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the CASAH variant

Applies when `(A == '1' && R == '0')`

<div>

    CASAH  <Ws>, <Wt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the CASALH variant

Applies when `(A == '1' && R == '1')`

<div>

    CASALH  <Ws>, <Wt>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the CASLH variant

Applies when `(A == '0' && R == '1')`

<div>

    CASLH  <Ws>, <Wt>, [<Xn|SP>{, #0}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSE) then EndOfDecode(Decode_UNDEF); end;
    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let acquire : boolean = A == ‘1’ && s != 31;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_cash_wsorwzr__3">​</a>

Is the 32-bit name of the general-purpose register to be compared and loaded, encoded in the “Rs” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_cash_wtorwzr__3">​</a>

Is the 32-bit name of the general-purpose register to be conditionally stored, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_cash_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    var address : bits(64);
    var comparevalue : bits(16);
    var newvalue : bits(16);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_CAS, acquire, release,
                                                           tagchecked, privileged, t, s);
    comparevalue = X{16}(s);
    newvalue = X{16}(t);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    let data : bits(16) = MemAtomic{16}(address, comparevalue, newvalue, accdesc);
    X{32}(s) = ZeroExtend{32}(data);

</div>
