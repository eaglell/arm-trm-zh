##### ​J1.4.865 UseASID

##### J1.4.865 UseASID

<div>

    // UseASID()
    // =========
    // Determine whether the translation context for the access requires ASID or is a global entry
    func UseASID(accesscontext : TLBContext) => boolean
    begin
        return HasUnprivileged(accesscontext.regime);
    end;

</div>
