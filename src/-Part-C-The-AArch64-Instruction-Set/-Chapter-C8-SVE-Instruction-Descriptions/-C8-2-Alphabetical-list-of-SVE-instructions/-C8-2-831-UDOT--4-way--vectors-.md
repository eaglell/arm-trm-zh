##### ​C8.2.831 UDOT
(4-way, vectors)

##### C8.2.831 UDOT (4-way, vectors)

Unsigned integer dot product (four-way)

This instruction calculates the dot product of a group of four unsigned 8-bit or 16-bit integer values held in each 32-bit or 64-bit element of the first source vector multiplied by a group of four unsigned 8-bit or 16-bit integer values in the corresponding 32-bit or 64-bit element of the second source vector, and then destructively adds the widened dot product to the corresponding 32-bit or 64-bit element of the destination vector.

This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a078?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a078" />

</div>

###### Encoding

<div>

    UDOT  <Zda>.<T>, <Zn>.<Tb>, <Zm>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_udot_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<T\>  
<a href="" id="isa_udot_z_zzz_t__18">​</a>

Is the size specifier, encoded in “size\<0\>”:

| **size\<0\>** | **\<T\>** |
|---------------|-----------|
| `0`           | `S`       |
| `1`           | `D`       |

<!-- -->

\<Zn\>  
<a href="" id="isa_udot_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_udot_z_zzz_tb__4">​</a>

Is the size specifier, encoded in “size\<0\>”:

| **size\<0\>** | **\<Tb\>** |
|---------------|------------|
| `0`           | `B`        |
| `1`           | `H`        |

<!-- -->

\<Zm\>  
<a href="" id="isa_udot_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        var res : bits(esize) = GetElem{esize, VL}(operand3, e);
        for i = 0 to 3 do
            let element1 : integer = UInt(GetElem{esize DIV 4, VL}(operand1, 4 * e + i));
            let element2 : integer = UInt(GetElem{esize DIV 4, VL}(operand2, 4 * e + i));
            res = res + element1 * element2;
        end;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
