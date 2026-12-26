##### ​C8.2.289
INDEX (immediates)

##### C8.2.289 INDEX (immediates)

Create index starting from and incremented by immediate

This instruction populates the destination vector by setting the first element to the first signed immediate integer operand and monotonically incrementing the value by the second signed immediate integer operand for each subsequent element. This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6b4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6b4" />

</div>

###### Encoding

<div>

    INDEX  <Zd>.<T>, #<imm1>, #<imm2>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = UInt(Zd);
    let imm1 : integer = SInt(imm5);
    let imm2 : integer = SInt(imm5b);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_index_z_ii_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_index_z_ii_t__55">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<imm1\>  
<a href="" id="isa_index_z_ii_imm1">​</a>

Is the first signed immediate operand, in the range -16 to 15, encoded in the “imm5” field.

<!-- -->

\<imm2\>  
<a href="" id="isa_index_z_ii_imm2">​</a>

Is the second signed immediate operand, in the range -16 to 15, encoded in the “imm5b” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    var result : bits(VL);
    for e = 0 to elements-1 do
        let index : integer = imm1 + e * imm2;
        result = SetElem{VL, esize}(result, e, index[esize-1:0]);
    end;
    Z{VL}(d) = result;

</div>
