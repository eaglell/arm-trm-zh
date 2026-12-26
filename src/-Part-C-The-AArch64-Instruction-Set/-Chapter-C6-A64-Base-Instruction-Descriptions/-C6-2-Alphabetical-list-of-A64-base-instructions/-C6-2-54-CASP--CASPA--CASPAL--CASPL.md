##### ​C6.2.54 CASP, CASPA, CASPAL, CASPL

##### C6.2.54 CASP, CASPA, CASPAL, CASPL

Compare and swap pair of words or doublewords in memory

This instruction reads a pair of 32-bit words or 64-bit doublewords from memory, and compares them against the values held in the first pair of registers. If the comparison is equal, the values in the second pair of registers are written to memory. If the comparison is not equal, the architecture permits writing the value read from the location to memory. If the writes are performed, the reads and writes occur atomically such that no other modification of the memory location can take place between the reads and writes.

- `CASPA` and `CASPAL` load from memory with acquire semantics.
  - `CASPL` and `CASPAL` store to memory with release semantics.
  - `CASP` has neither acquire nor release semantics.

The architecture permits that the data read clears any exclusive monitors associated with that location, even if the compare subsequently fails.

If the instruction generates a synchronous Data Abort, the registers which are compared and loaded, that is `<Ws>` and `<W(s+1)>`, or `<Xs>` and `<X(s+1)>`, are restored to the values held in the registers before the instruction was executed.

For a `CASP` or `CASPA` instruction, when `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>`, this signals to the memory system that an additional subsequent `CASP`, `CASPA`, `CASPAL`, or `CASPL` access to the specified location is expected to occur in the near future in the absence of taking an exception or exceptional software conditions. The memory system can respond by taking actions that are expected to enable the subsequent `CASP`, `CASPA`, `CASPAL`, or `CASPL` access to succeed when it does occur.

A code sequence starting with a `CASP` or `CASPA` instruction for which `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>`, and ending with a subsequent `CASP`, `CASPA`, `CASPAL`, or `CASPL` to the same location, exhibits the following properties for best performance when the location may be accessed concurrently, on one or more other PEs:

- The sequence does not contain any direct System register writes, address translation instructions, cache or TLB maintenance operations, exception producing instructions, exception returns, or `ISB` barriers.
- The execution of the sequence includes 32 or fewer instructions.
- The value provided in `<Ws>` or `<Xs>` of the first `CASP` or `CASPA` is a value likely to result in the comparison failing. A failing comparison result may lead to better performance due to the hardware not performing a write to memory.

> #### Note
>
> For a `CASP` or `CASPA` instruction, when `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>`, the value in memory is not modified, because the `CASP` or `CASPA` either fails its compare or writes the same value back to memory.
>
> For performance reasons, Arm recommends that software not use a `CASP` or `CASPA` instruction when `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>` in a routine that includes a subsequent `CASP`, `CASPA`, `CASPAL`, or `CASPL` for any of the following purposes:
>
> - To load the value that will be compared to conditionally determine whether or not to execute the subsequent `CASP`, `CASPA`, `CASPAL`, or `CASPL`.
> - As a form of prefetch executed between the instruction loading the value that will be compared and the subsequent compare instruction that conditionally determines whether or not to execute the subsequent `CASP`, `CASPA`, `CASPAL`, or `CASPL`.
>
> This guidance does not apply when `<Ws>` or `<Xs>` specifies the same register as `<Wt>` or `<Xt>` for a `CASP` or `CASPA` instruction and the compare between the `CASP` or `CASPA` and the subsequent `CASP`, `CASPA`, `CASPAL`, or `CASPL` is intended to detect an exceptional software condition such that the result of the compare does not prevent the subsequent `CASP`, `CASPA`, `CASPAL`, or `CASPL` from executing under normal operating conditions.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

###### No offset

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad2f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad2f" />

</div>

###### Encoding for the 32-bit CASP variant

Applies when `(sz == '0' && A == '0' && R == '0')`

<div>

    CASP  <Ws>, <W(s+1)>, <Wt>, <W(t+1)>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 32-bit CASPA variant

Applies when `(sz == '0' && A == '1' && R == '0')`

<div>

    CASPA  <Ws>, <W(s+1)>, <Wt>, <W(t+1)>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 32-bit CASPAL variant

Applies when `(sz == '0' && A == '1' && R == '1')`

<div>

    CASPAL  <Ws>, <W(s+1)>, <Wt>, <W(t+1)>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 32-bit CASPL variant

Applies when `(sz == '0' && A == '0' && R == '1')`

<div>

    CASPL  <Ws>, <W(s+1)>, <Wt>, <W(t+1)>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit CASP variant

Applies when `(sz == '1' && A == '0' && R == '0')`

<div>

    CASP  <Xs>, <X(s+1)>, <Xt>, <X(t+1)>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit CASPA variant

Applies when `(sz == '1' && A == '1' && R == '0')`

<div>

    CASPA  <Xs>, <X(s+1)>, <Xt>, <X(t+1)>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit CASPAL variant

Applies when `(sz == '1' && A == '1' && R == '1')`

<div>

    CASPAL  <Xs>, <X(s+1)>, <Xt>, <X(t+1)>, [<Xn|SP>{, #0}]

</div>

###### Encoding for the 64-bit CASPL variant

Applies when `(sz == '1' && A == '0' && R == '1')`

<div>

    CASPL  <Xs>, <X(s+1)>, <Xt>, <X(t+1)>, [<Xn|SP>{, #0}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSE) then EndOfDecode(Decode_UNDEF); end;
    if Rs[0] == ‘1’ || Rt[0] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 32 << UInt(sz);
    let acquire : boolean = A == ‘1’;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_casp_ws">​</a>

Is the 32-bit name of the first general-purpose register to be compared and loaded, encoded in the “Rs” field. \<Ws\> must be an even-numbered register.

<!-- -->

\<W(s+1)\>  
<a href="" id="isa_casp_wsplus1">​</a>

Is the 32-bit name of the second general-purpose register to be compared and loaded.

<!-- -->

\<Wt\>  
<a href="" id="isa_casp_wt">​</a>

Is the 32-bit name of the first general-purpose register to be conditionally stored, encoded in the “Rt” field. \<Wt\> must be an even-numbered register.

<!-- -->

\<W(t+1)\>  
<a href="" id="isa_casp_wtplus1">​</a>

Is the 32-bit name of the second general-purpose register to be conditionally stored.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_casp_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_casp_xs">​</a>

Is the 64-bit name of the first general-purpose register to be compared and loaded, encoded in the “Rs” field. \<Xs\> must be an even-numbered register.

<!-- -->

\<X(s+1)\>  
<a href="" id="isa_casp_xsplus1">​</a>

Is the 64-bit name of the second general-purpose register to be compared and loaded.

<!-- -->

\<Xt\>  
<a href="" id="isa_casp_xt">​</a>

Is the 64-bit name of the first general-purpose register to be conditionally stored, encoded in the “Rt” field. \<Xt\> must be an even-numbered register.

<!-- -->

\<X(t+1)\>  
<a href="" id="isa_casp_xtplus1__3">​</a>

Is the 64-bit name of the second general-purpose register to be conditionally stored.

###### Operation

<div>

    var address : bits(64);
    var comparevalue : bits(2*datasize);
    var newvalue : bits(2*datasize);
    let s1 : bits(datasize) = X{datasize}(s);
    let s2 : bits(datasize) = X{datasize}(s+1);
    let t1 : bits(datasize) = X{datasize}(t);
    let t2 : bits(datasize) = X{datasize}(t+1);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_CAS, acquire, release,
                                                           tagchecked, privileged, t, t+1, s, s+1);
    comparevalue = if BigEndian(accdesc.acctype) then s1::s2 else s2::s1;
    newvalue     = if BigEndian(accdesc.acctype) then t1::t2 else t2::t1;
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    let data : bits(2*datasize) = MemAtomic{2*datasize}(address, comparevalue, newvalue, accdesc);
    if BigEndian(accdesc.acctype) then
        X{datasize}(s)   = data[2*datasize-1:datasize];
        X{datasize}(s+1) = data[datasize-1:0];
    else
        X{datasize}(s)   = data[datasize-1:0];
        X{datasize}(s+1) = data[2*datasize-1:datasize];
    end;

</div>
