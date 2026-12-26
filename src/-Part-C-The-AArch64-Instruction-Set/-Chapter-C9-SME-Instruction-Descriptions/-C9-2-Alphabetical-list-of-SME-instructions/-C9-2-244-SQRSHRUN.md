##### ​C9.2.244
SQRSHRUN

##### C9.2.244 SQRSHRUN

Multi-vector signed saturating rounding shift right narrow by immediate to interleaved unsigned integer

This instruction shifts right by an immediate value the signed integer value in each element of the four source vectors, and places the four-way interleaved rounded results in the quarter-width destination elements. Each result element is saturated to the quarter-width N-bit element’s unsigned integer range 0 to (2<sup>N</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per source element.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae60?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae60" />

</div>

###### Encoding

<div>

    SQRSHRUN  <Zd>.<T>, { <Zn1>.<Tb>-<Zn4>.<Tb> }, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if tsize == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << HighestSetBitNZ(tsize);
    let n : integer = UInt(Zn::‘00’);
    let d : integer = UInt(Zd);
    let shift : integer = 8 * esize - UInt(tsize::imm5);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqrshrun_z_mz4_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqrshrun_z_mz4_t__89">​</a>

Is the size specifier, encoded in “tsize”:

| **tsize** | **\<T\>**  |
|-----------|------------|
| `00`      | `RESERVED` |
| `01`      | `B`        |
| `1x`      | `H`        |

<!-- -->

\<Zn1\>  
<a href="" id="isa_sqrshrun_z_mz4_zn1__6">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Tb\>  
<a href="" id="isa_sqrshrun_z_mz4_tb__15">​</a>

Is the size specifier, encoded in “tsize”:

| **tsize** | **\<Tb\>** |
|-----------|------------|
| `00`      | `RESERVED` |
| `01`      | `S`        |
| `1x`      | `D`        |

<!-- -->

\<Zn4\>  
<a href="" id="isa_sqrshrun_z_mz4_zn4__3">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zn” times 4 plus 3.

<!-- -->

\<const\>  
<a href="" id="isa_sqrshrun_z_mz4_const__11">​</a>

Is the immediate shift amount, in the range 1 to number of bits per source element, encoded in “tsize:imm5”.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (4 * esize);
    var result : bits(VL);
    for e = 0 to elements-1 do
        for i = 0 to 3 do
            let operand : bits(VL) = Z{VL}(n+i);
            let element : bits(4 * esize) = GetElem{4 * esize, VL}(operand, e);
            let res : integer = (SInt(element) + 1 << (shift-1)) >> shift;
            result = SetElem{VL, esize}(result, 4*e + i, UnsignedSat{esize}(res));
        end;
    end;
    Z{VL}(d) = result;

</div>
