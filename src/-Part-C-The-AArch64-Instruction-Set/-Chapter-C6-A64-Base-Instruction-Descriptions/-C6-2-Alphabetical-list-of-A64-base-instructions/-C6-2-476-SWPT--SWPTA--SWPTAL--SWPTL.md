##### ​C6.2.476 SWPT, SWPTA, SWPTAL,
SWPTL

##### C6.2.476 SWPT, SWPTA, SWPTAL, SWPTL

Swap unprivileged

This instruction atomically loads a 32-bit word or 64-bit doubleword from a memory location, and stores the value held in a register back to the same memory location. The value initially loaded from memory is returned in the destination register.

- If the destination register is not one of `WZR` or `XZR`, `SWPTA` and `SWPTAL` load from memory with acquire semantics.
  - `SWPTL` and `SWPTAL` store to memory with release semantics.
  - `SWPT` has neither acquire nor release semantics.

For more information about memory ordering semantics, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

Explicit Memory effects produced by the instruction behave as if the instruction was executed at EL0 if the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of PSTATE.UAO is 0 and either:

- The instruction is executed at EL1.
- The instruction is executed at EL2 when the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2()</a>.{E2H, TGE} is `'11'`.

Otherwise, the Explicit Memory effects operate with the restrictions determined by the Exception level at which the instruction is executed.

###### Integer

###### (FEAT_LSUI)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b385?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b385" />

</div>

###### Encoding for the 32-bit SWPT variant

Applies when `(sz == '0' && A == '0' && R == '0')`

<div>

    SWPT  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit SWPTA variant

Applies when `(sz == '0' && A == '1' && R == '0')`

<div>

    SWPTA  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit SWPTAL variant

Applies when `(sz == '0' && A == '1' && R == '1')`

<div>

    SWPTAL  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 32-bit SWPTL variant

Applies when `(sz == '0' && A == '0' && R == '1')`

<div>

    SWPTL  <Ws>, <Wt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit SWPT variant

Applies when `(sz == '1' && A == '0' && R == '0')`

<div>

    SWPT  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit SWPTA variant

Applies when `(sz == '1' && A == '1' && R == '0')`

<div>

    SWPTA  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit SWPTAL variant

Applies when `(sz == '1' && A == '1' && R == '1')`

<div>

    SWPTAL  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Encoding for the 64-bit SWPTL variant

Applies when `(sz == '1' && A == '0' && R == '1')`

<div>

    SWPTL  <Xs>, <Xt>, [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSUI) then EndOfDecode(Decode_UNDEF); end;
    let s : integer{} = UInt(Rs);
    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let datasize : integer{} = 32 << UInt(sz);
    let regsize : integer{} = if datasize == 64 then 64 else 32;
    let acquire : boolean = A == ‘1’ && Rt != ‘11111’;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;

</div>

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_swpt_wsorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be stored, encoded in the “Rs” field.

<!-- -->

\<Wt\>  
<a href="" id="isa_swpt_wtorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_swpt_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_swpt_xsorxzr">​</a>

Is the 64-bit name of the general-purpose register to be stored, encoded in the “Rs” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_swpt_xtorxzr__8">​</a>

Is the 64-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

###### Operation

<div>

    var address : bits(64);
    var data : bits(datasize);
    var store_value : bits(datasize);
    let privileged : boolean = AArch64_IsUnprivAccessPriv();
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
