##### ​C6.2.205 LDCLRP, LDCLRPA, LDCLRPAL,
LDCLRPL

##### C6.2.205 LDCLRP, LDCLRPA, LDCLRPAL, LDCLRPL

Atomic bit clear on quadword

This instruction atomically loads a 128-bit quadword from memory, performs a bitwise AND with the complement of the value held in a pair of registers on it, and stores the result back to memory. The value initially loaded from memory is returned in the same pair of registers.

- `LDCLRPA` and `LDCLRPAL` load from memory with acquire semantics.
  - `LDCLRPL` and `LDCLRPAL` store to memory with release semantics.
  - `LDCLRP` has neither acquire nor release semantics.

###### Integer

###### (FEAT_LSE128)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a296?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a296" />

</div>

###### Encoding for the LDCLRP variant

Applies when `(A == '0' && R == '0')`

<div>

    LDCLRP  <Xt1>, <Xt2>, [<Xn|SP>]

</div>

###### Encoding for the LDCLRPA variant

Applies when `(A == '1' && R == '0')`

<div>

    LDCLRPA  <Xt1>, <Xt2>, [<Xn|SP>]

</div>

###### Encoding for the LDCLRPAL variant

Applies when `(A == '1' && R == '1')`

<div>

    LDCLRPAL  <Xt1>, <Xt2>, [<Xn|SP>]

</div>

###### Encoding for the LDCLRPL variant

Applies when `(A == '0' && R == '1')`

<div>

    LDCLRPL  <Xt1>, <Xt2>, [<Xn|SP>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_LSE128) then EndOfDecode(Decode_UNDEF); end;
    if Rt  == ‘11111’ then EndOfDecode(Decode_UNDEF); end;
    if Rt2 == ‘11111’ then EndOfDecode(Decode_UNDEF); end;
    let t : integer{} = UInt(Rt);
    let t2 : integer{} = UInt(Rt2);
    let n : integer{} = UInt(Rn);
    let acquire : boolean = A == ‘1’;
    let release : boolean = R == ‘1’;
    let tagchecked : boolean = n != 31;
    var rt_unknown : boolean = FALSE;
    if t == t2 then
        let c : Constraint = ConstrainUnpredictable(Unpredictable_LSE128OVERLAP);
        assert c IN {Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
        case c of
            when Constraint_UNKNOWN =>    rt_unknown = TRUE;    // result is UNKNOWN
            when Constraint_UNDEF =>      EndOfDecode(Decode_UNDEF);
            when Constraint_NOP =>        EndOfDecode(Decode_NOP);
        end;
    end;

</div>

For information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#128_bit_atomic_memory_operations" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-17-CONSTRAINED-UNPREDICTABLE-behavior-for-A64-instructions?lang=en#128_bit_atomic_memory_operations">128-bit Atomic Memory Operations</a>.

###### Assembler Symbols

\<Xt1\>  
<a href="" id="isa_ldclrp_xt1orxzr">​</a>

Is the 64-bit name of the first general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xt2\>  
<a href="" id="isa_ldclrp_xt2orxzr">​</a>

Is the 64-bit name of the second general-purpose register to be transferred, encoded in the “Rt2” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_ldclrp_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    var address : bits(64);
    let value1 : bits(64) = X{64}(t);
    let value2 : bits(64) = X{64}(t2);
    var data : bits(128);
    var store_value : bits(128);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_BIC, acquire, release,
                                                           tagchecked, privileged, t, t2, t, t2);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    store_value = if BigEndian(accdesc.acctype) then value1::value2 else value2::value1;
    let comparevalue : bits(128) = ARBITRARY : bits(128); // Irrelevant when not executing CAS
    data = MemAtomic{128}(address, comparevalue, store_value, accdesc);
    if rt_unknown then
        data = ARBITRARY : bits(128);
    end;
    if BigEndian(accdesc.acctype) then
        X{64}(t)  = data[127:64];
        X{64}(t2) = data[63:0];
    else
        X{64}(t)  = data[63:0];
        X{64}(t2) = data[127:64];
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
