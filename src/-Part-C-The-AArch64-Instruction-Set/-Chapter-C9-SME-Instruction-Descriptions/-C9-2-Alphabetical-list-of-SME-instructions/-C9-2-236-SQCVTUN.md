##### ​C9.2.236
SQCVTUN

##### C9.2.236 SQCVTUN

Multi-vector signed saturating extract narrow to interleaved unsigned integer

This instruction saturates the signed integer value in each element of the four source vectors to unsigned integer value that is quarter the original source element width, and places the four-way interleaved results in the quarter-width destination elements.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa71?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa71" />

</div>

###### Encoding

<div>

    SQCVTUN  <Zd>.<T>, { <Zn1>.<Tb>-<Zn4>.<Tb> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(sz);
    let n : integer = UInt(Zn::‘00’);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqcvtun_z_mz4_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqcvtun_z_mz4_t__88">​</a>

Is the size specifier, encoded in “sz”:

| **sz** | **\<T\>** |
|--------|-----------|
| `0`    | `B`       |
| `1`    | `H`       |

<!-- -->

\<Zn1\>  
<a href="" id="isa_sqcvtun_z_mz4_zn1__6">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Tb\>  
<a href="" id="isa_sqcvtun_z_mz4_tb__14">​</a>

Is the size specifier, encoded in “sz”:

| **sz** | **\<Tb\>** |
|--------|------------|
| `0`    | `S`        |
| `1`    | `D`        |

<!-- -->

\<Zn4\>  
<a href="" id="isa_sqcvtun_z_mz4_zn4__3">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zn” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (4 * esize);
    var result : bits(VL);
    for e = 0 to elements-1 do
        for i = 0 to 3 do
            let operand : bits(VL) = Z{VL}(n+i);
            let element : integer = SInt(GetElem{4 * esize, VL}(operand, e));
            result = SetElem{VL, esize}(result, 4*e + i, UnsignedSat{esize}(element));
        end;
    end;
    Z{VL}(d) = result;

</div>
