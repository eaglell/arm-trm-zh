##### ​C8.2.40
BCAX

##### C8.2.40 BCAX

Bitwise clear and exclusive-OR

This instruction performs a bitwise AND between elements of the second source vector and the inverted corresponding elements of the third source vector, then an exclusive-OR between the results and the corresponding elements of the first source vector. The final results are destructively placed in the corresponding elements of the destination and first source vector. This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dbe?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dbe" />

</div>

###### Encoding

<div>

    BCAX  <Zdn>.D, <Zdn>.D, <Zm>.D, <Zk>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let m : integer = UInt(Zm);
    let k : integer = UInt(Zk);
    let dn : integer = UInt(Zdn);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_bcax_z_zzz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bcax_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<Zk\>  
<a href="" id="isa_bcax_z_zzz_zk">​</a>

Is the name of the third source scalable vector register, encoded in the “Zk” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(k);
    Z{VL}(dn) = operand1 XOR (operand2 AND NOT operand3);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
