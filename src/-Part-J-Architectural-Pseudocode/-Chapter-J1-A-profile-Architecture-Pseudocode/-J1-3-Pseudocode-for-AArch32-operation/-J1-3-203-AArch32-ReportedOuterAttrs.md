##### ​J1.3.203
AArch32_ReportedOuterAttrs

##### J1.3.203 AArch32_ReportedOuterAttrs

<div>

    // AArch32_ReportedOuterAttrs()
    // ============================
    // The value returned in this field can be the resulting attribute, as determined by any permitted
    // implementation choices and any applicable configuration bits, instead of the value that appears
    // in the translation table descriptor.
    impdef func AArch32_ReportedOuterAttrs(attrs : bits(2)) => bits(2)
    begin
        return attrs;
    end;

</div>
