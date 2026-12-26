##### ​C6.2.88 CLRBHB

##### C6.2.88 CLRBHB

Clear branch history

This instruction can be used to clear the branch history.

For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-6-Branch-history?lang=en#branch_history" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-5-Restrictions-on-the-effects-of-speculation/-B2-5-6-Branch-history?lang=en#branch_history">Branch history</a>.

###### System

###### (FEAT_CLRBHB)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b31?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b31" />

</div>

###### Encoding

<div>

    CLRBHB

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_CLRBHB) then EndOfDecode(Decode_NOP); end;

</div>

###### Operation

<div>

    Hint_CLRBHB();

</div>
