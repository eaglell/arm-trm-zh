##### ​J1.4.697 Broadcast

##### J1.4.697 Broadcast

<div>

    // Broadcast
    // =========
    type Broadcast of enumeration {
        Broadcast_ISH,
        Broadcast_ForcedISH,
        Broadcast_ISH_CnP,          // Broadcast only to PEs which would share TLB entries if CnP is 1.
        Broadcast_OSHnISH,          // Broadcast only to PEs in the Outer shareability domain, but not
                                    // in the Inner shareability domain.
        Broadcast_OSH,
        Broadcast_NSH
    };

</div>
