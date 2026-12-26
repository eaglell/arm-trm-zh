##### ​C8.2.570
SADDV

##### C8.2.570 SADDV

Signed add reduction to scalar

This instruction adds all the signed elements of the source vector, and places the result in the SIMD&FP scalar destination register. Narrow elements are first sign-extended to 64 bits. Inactive elements in the source vector are treated as zero.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a899?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a899" />

</div>

###### Encoding

<div>

    SADDV  <Dd>, <Pg>, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Vd);

</div>

###### Assembler Symbols

\<Dd\>  
<a href="" id="isa_saddv_r_p_z_dd__2">​</a>

Is the 64-bit name of the destination SIMD&FP register, encoded in the “Vd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_saddv_r_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_saddv_r_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<T\>  
<a href="" id="isa_saddv_r_p_z_t__80">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `B`        |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = Z{VL}(n);
    var sum : integer = 0;
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element : bits(esize) = GetElem{esize, VL}(operand, e);
            sum = sum + SInt(element);
        end;
    end;
    V{64}(d) = sum[63:0];

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
