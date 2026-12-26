##### ​C6.2.240 LDSMIN, LDSMINA, LDSMINAL,
LDSMINL

##### C6.2.240 LDSMIN, LDSMINA, LDSMINAL, LDSMINL

Atomic signed minimum on word or doubleword

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, compares it against the value held in a register, and stores the smaller value back to memory, treating the values as signed numbers. The value initially loaded from memory is returned in the destination register.

- If the destination register is not one of `WZR` or `XZR`, `LDSMINA` and `LDSMINAL` load from memory with acquire semantics.
  - `LDSMINL` and `LDSMINAL` store to memory with release semantics.
  - `LDSMIN` has neither acquire nor release semantics.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-433-STSMIN--STSMINL?lang=en#isa_stsmin_ldsmin" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-433-STSMIN--STSMINL?lang=en#isa_stsmin_ldsmin">STSMIN, STSMINL</a>.

###### Integer

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5ce?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5ce" />

</div>

###### Encoding for the 32-bit no memory ordering variant

Applies when `(size == '10' && A == '0' && R == '0')`

<div>

    LDSMIN  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit acquire variant

Applies when `(size == '10' && A == '1' && R == '0')`

<div>

    LDSMINA  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit acquire-release variant

Applies when `(size == '10' && A == '1' && R == '1')`

<div>

    LDSMINAL  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit release variant

Applies when `(size == '10' && A == '0' && R == '1')`

<div>

    LDSMINL  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit no memory ordering variant

Applies when `(size == '11' && A == '0' && R == '0')`

<div>

    LDSMIN  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit acquire variant

Applies when `(size == '11' && A == '1' && R == '0')`

<div>

    LDSMINA  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit acquire-release variant

Applies when `(size == '11' && A == '1' && R == '1')`

<div>

    LDSMINAL  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit release variant

Applies when `(size == '11' && A == '0' && R == '1')`

<div>

    LDSMINL  <Xs>, <Xt>, [<Xn|SP>]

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
<a href="" id="isa_ldsmin_wsorwzr">​</a>

Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_ldsmin_wtorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldsmin_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_ldsmin_xsorxzr__2">​</a>

Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_ldsmin_xtorxzr__8">​</a>

Is the 64-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

###### Alias Conditions

| **Alias**         | **Is preferred when**       |
|-------------------|-----------------------------|
| `STSMIN, STSMINL` | `A == '0' && Rt == '11111'` |

###### Operation

<div>

    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_SMIN, acquire, release,
                                                           tagchecked, privileged, t, s);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    let comparevalue : bits(datasize) = ARBITRARY : bits(datasize); // Irrelevant when not executing CAS
    let value : bits(datasize) = X{datasize}(s);
    let data : bits(datasize) = MemAtomic{datasize}(address, comparevalue, value, accdesc);
    if t != 31 then
        X{regsize}(t) = ZeroExtend{regsize}(data);
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
