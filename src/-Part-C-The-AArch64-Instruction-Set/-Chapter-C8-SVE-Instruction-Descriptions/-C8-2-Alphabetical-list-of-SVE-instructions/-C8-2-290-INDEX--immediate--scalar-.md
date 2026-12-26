##### ​C8.2.290
INDEX (immediate, scalar)

##### C8.2.290 INDEX (immediate, scalar)

Create index starting from immediate and incremented by general-purpose register

This instruction populates the destination vector by setting the first element to the first signed immediate integer operand and monotonically incrementing the value by the second signed scalar integer operand for each subsequent element. The scalar source operand is a general-purpose register in which only the least significant bits corresponding to the vector element size are used and any remaining bits are ignored. This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8affc?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8affc" />

</div>

###### Encoding

<div>

    INDEX  <Zd>.<T>, #<imm>, <R><m>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let m : integer = UInt(Rm);
    let d : integer = UInt(Zd);
    let imm : integer = SInt(imm5);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_index_z_ir_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_index_z_ir_t__56">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<imm\>  
<a href="" id="isa_index_z_ir_imm__43">​</a>

Is the signed immediate operand, in the range -16 to 15, encoded in the “imm5” field.

<!-- -->

\<R\>  
<a href="" id="isa_index_z_ir_r__5">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<R\>** |
|----------|-----------|
| `00`     | `W`       |
| `01`     | `W`       |
| `10`     | `W`       |
| `11`     | `X`       |

<!-- -->

\<m\>  
<a href="" id="isa_index_z_ir_m__3">​</a>

Is the number \[0-30\] of the source general-purpose register or the name ZR (31), encoded in the “Rm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand2 : bits(esize) = X{esize}(m);
    let element2 : integer = SInt(operand2);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let index : integer = imm + e * element2;
        result = SetElem{VL, esize}(result, e, index[esize-1:0]);
    end;
    Z{VL}(d) = result;

</div>
