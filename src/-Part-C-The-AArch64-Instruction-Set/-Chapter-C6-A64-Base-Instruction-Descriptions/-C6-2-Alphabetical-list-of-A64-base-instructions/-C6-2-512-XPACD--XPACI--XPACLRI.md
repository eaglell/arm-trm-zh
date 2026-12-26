##### ​C6.2.512 XPACD, XPACI, XPACLRI

##### C6.2.512 XPACD, XPACI, XPACLRI

Strip Pointer Authentication Code

This instruction removes the Pointer Authentication Code from an address. The address is in the specified general-purpose register for `XPACI` and `XPACD`, and is in LR for `XPACLRI`.

The `XPACD` instruction is used for data addresses, and `XPACI` and `XPACLRI` are used for instruction addresses.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-512-XPACD--XPACI--XPACLRI?lang=en#isa_xpac_iclass_integer" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-512-XPACD--XPACI--XPACLRI?lang=en#isa_xpac_iclass_integer">Integer</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-512-XPACD--XPACI--XPACLRI?lang=en#isa_xpac_iclass_system" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-512-XPACD--XPACI--XPACLRI?lang=en#isa_xpac_iclass_system">System</a>

###### Integer

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7a3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7a3" />

</div>

###### Encoding for the XPACD variant

Applies when `(D == '1')`

<div>

    XPACD  <Xd>

</div>

###### Encoding for the XPACI variant

Applies when `(D == '0')`

<div>

    XPACI  <Xd>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let data : boolean = D == ‘1’;

</div>

###### System

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1cc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1cc" />

</div>

###### Encoding

<div>

    XPACLRI

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_NOP); end;
    let d : integer{} = 30;
    let data : boolean = FALSE;

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_xpac_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

###### Operation

<div>

    X{64}(d) = Strip(X{64}(d), data);

</div>
