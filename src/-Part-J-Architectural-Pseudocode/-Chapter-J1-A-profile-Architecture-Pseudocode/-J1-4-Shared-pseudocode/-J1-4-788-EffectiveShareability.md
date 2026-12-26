##### ​J1.4.788 EffectiveShareability

##### J1.4.788 EffectiveShareability

<div>

    // EffectiveShareability()
    // =======================
    // Force Outer Shareability on Device and Normal iNCoNC memory
    func EffectiveShareability(memattrs : MemoryAttributes) => Shareability
    begin
        if (memattrs.memtype == MemType_Device ||
              (memattrs.inner.attrs == MemAttr_NC &&
               memattrs.outer.attrs == MemAttr_NC)) then
            return Shareability_OSH;
        else
            return memattrs.shareability;
        end;
    end;

</div>
