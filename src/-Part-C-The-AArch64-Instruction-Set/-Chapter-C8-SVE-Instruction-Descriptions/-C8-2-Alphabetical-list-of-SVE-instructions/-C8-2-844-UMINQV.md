##### ​C8.2.844
UMINQV

##### C8.2.844 UMINQV

Unsigned minimum reduction of quadword vector segments

This instruction determines the unsigned minimum of the elements in the same position from each 128-bit source vector segment, and places each result into the corresponding element of the 128-bit SIMD&FP destination register. Inactive elements in the source vector are treated as the maximum unsigned integer for the element size.

###### SVE2

###### (FEAT_SVE2p1 \|\| FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab19?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab19" />

</div>

###### Encoding

<div>

    UMINQV  <Vd>.<T>, <Pg>, <Zn>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Vd);
    let unsigned : boolean = TRUE;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_uminqv_z_p_z_vd__5">​</a>

Is the name of the destination SIMD&FP register, encoded in the “Vd” field.

<!-- -->

\<T\>  
<a href="" id="isa_uminqv_z_p_z_t__10">​</a>

Is an arrangement specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `16B`     |
| `01`     | `8H`      |
| `10`     | `4S`      |
| `11`     | `2D`      |

<!-- -->

\<Pg\>  
<a href="" id="isa_uminqv_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_uminqv_z_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_uminqv_z_p_z_tb__3">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<Tb\>** |
|----------|------------|
| `00`     | `B`        |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let segments : integer{} = VL DIV 128;
    let elempersegment : integer{} = 128 DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    var result : bits(128) = Zeros{128};
    var stmp : bits(128) = Zeros{128};
    var dtmp : integer;
    for e = 0 to elempersegment-1 do
        dtmp = if unsigned then 2^esize - 1 else 2^(esize-1) - 1;
        for s = 0 to segments-1 do
            if ActivePredicateElement{PL}(mask, s * elempersegment + e, esize) then
                stmp = GetElem{128, VL}(operand, s);
                let opelt : bits(esize) = GetElem{esize, 128}(stmp, e);
                dtmp = Min(dtmp, UInt(opelt));
            end;
        end;
        result = SetElem{128, esize}(result, e, dtmp[esize-1:0]);
    end;
    V{128}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
