##### ​C6.2.257
LDUMAXH, LDUMAXAH, LDUMAXALH, LDUMAXLH

##### C6.2.257 LDUMAXH, LDUMAXAH, LDUMAXALH, LDUMAXLH

Atomic unsigned maximum on halfword

This instruction atomically loads a 16-bit halfword from memory, compares it against the value held in a register, and stores the larger value back to memory, treating the values as unsigned numbers. The value initially loaded from memory is returned in the destination register.

- If the destination register is not `WZR`, `LDUMAXAH` and `LDUMAXALH` load from memory with acquire semantics.
  - `LDUMAXLH` and `LDUMAXALH` store to memory with release semantics.
  - `LDUMAXH` has neither acquire nor release semantics.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-447-STUMAXH--STUMAXLH?lang=en#isa_stumaxh_ldumaxh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-447-STUMAXH--STUMAXLH?lang=en#isa_stumaxh_ldumaxh">STUMAXH, STUMAXLH</a>.

###### Integer

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0c6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0c6" />

</div>

###### Encoding for the No memory ordering variant

Applies when `(A == '0' && R == '0')`

<div>

    LDUMAXH  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the Acquire variant

Applies when `(A == '1' && R == '0')`

<div>

    LDUMAXAH  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the Acquire-release variant

Applies when `(A == '1' && R == '1')`

<div>

    LDUMAXALH  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the Release variant

Applies when `(A == '0' && R == '1')`

<div>

    LDUMAXLH  <Ws>, <Wt>, [<Xn|SP>]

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
<a href="" id="isa_ldumaxh_wsorwzr">​</a>

Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_ldumaxh_wtorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldumaxh_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Alias Conditions

| **Alias**           | **Is preferred when**       |
|---------------------|-----------------------------|
| `STUMAXH, STUMAXLH` | `A == '0' && Rt == '11111'` |

###### Operation

<div>

    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_UMAX, acquire, release,
                                                           tagchecked, privileged, t, s);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    let comparevalue : bits(16) = ARBITRARY : bits(16); // Irrelevant when not executing CAS
    let value : bits(16) = X{16}(s);
    let data : bits(16) = MemAtomic{16}(address, comparevalue, value, accdesc);
    if t != 31 then
        X{32}(t) = ZeroExtend{32}(data);
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
