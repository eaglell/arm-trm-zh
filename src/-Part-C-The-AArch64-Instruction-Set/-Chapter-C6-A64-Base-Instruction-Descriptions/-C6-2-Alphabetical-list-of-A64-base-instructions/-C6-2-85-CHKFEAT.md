##### ​C6.2.85
CHKFEAT

##### C6.2.85 CHKFEAT

Check feature status

This instruction indicates the status of features. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-11-Check-Feature?lang=en#beijjifdf2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-11-Check-Feature?lang=en#beijjifdf2">Check Feature</a>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_chk">FEAT_CHK</a> is not implemented, this instruction executes as a `NOP`.

###### System

###### (FEAT_CHK)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adc0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adc0" />

</div>

###### Encoding

<div>

    CHKFEAT  X16

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_CHK) then EndOfDecode(Decode_NOP); end;

</div>

###### Operation

<div>

    X{64}(16) = AArch64_ChkFeat(X{64}(16));

</div>
