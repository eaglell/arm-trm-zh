##### ​C8.2.26 AND
(predicates)

##### C8.2.26 AND (predicates)

Bitwise AND predicates

This instruction performs a bitwise AND between the Active elements of the first source predicate and the corresponding elements of the second source predicate, and places the results in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction does not set the condition flags.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-467-MOV--predicate--zeroing-?lang=en#isa_mov_and_p_p_pp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-467-MOV--predicate--zeroing-?lang=en#isa_mov_and_p_p_pp">MOV (predicate, zeroing)</a>.

###### Not setting the condition flags

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad39?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad39" />

</div>

###### Encoding

<div>

    AND  <Pd>.B, <Pg>/Z, <Pn>.B, <Pm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Pn);
    let m : integer = UInt(Pm);
    let d : integer = UInt(Pd);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_and_p_p_pp_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_and_p_p_pp_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_and_p_p_pp_pn__2">​</a>

Is the name of the first source scalable predicate register, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_and_p_p_pp_pm__2">​</a>

Is the name of the second source scalable predicate register, encoded in the “Pm” field.

###### Alias Conditions

| **Alias**                  | **Is preferred when**  |
|----------------------------|------------------------|
| `MOV (predicate, zeroing)` | `S == '0' && Pn == Pm` |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(PL) = P{PL}(n);
    let operand2 : bits(PL) = P{PL}(m);
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        let element1 : bit = PredicateElement{PL}(operand1, e, esize);
        let element2 : bit = PredicateElement{PL}(operand2, e, esize);
        var pelement : bits(psize);
        if ActivePredicateElement{PL}(mask, e, esize) then
            pelement = ZeroExtend{psize}(element1 AND element2);
        else
            pelement = ZeroExtend{psize}(‘0’);
        end;
        result = SetElem{PL, psize}(result, e, pelement);
    end;
    P{PL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
