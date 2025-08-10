## Bedmaster sample tree structure
```
bedmaster/
├── vitals/                           
│   └── apnea | art1d | art1m | art1r | art1s | art2d | art2m | art2r | art2s | asbramp | co2ex | co2in | co2rr | cpp2 | cpp3 | cpp4 | cuff | cvp1 | cvp2 | cvp3 | cvp4 | cvp5 | cvp6 | deltatmp | dynres | fem1d | fem1m | fem1r | fem1s | fem2d | fem2m | fem2r | fem2s | fem3d | fem3m | fem3r | fem3s | flwr | flwtrig | hr | i:e | icp1 | icp2 | icp3 | icp4 | in_hld | inspmeas | insptm | la4 | mawp | mv | nbpd | nbpm | nbps | peep | pip | pplat | prssup | ptrr | pvc | resp | sens | setfio2 | setie | setpcp | settv | sp5 | spo2% | spo2r | spontmv | statres | stavf | stavl | stavr | sti | stii | stiii | stv | stv1 | stv2 | stv3 | stv4 | stv5 | stv6 | tmp1 | tv | vent_rate | art1 | art1fem1 | co2 | cvp2 | cvp3 | cvp5 | fem2 | fem3 | i | icp1 | icp2 | icp3 | icp4 | icp4la4 | ii | iii | rr | spo2 | v
│       ├── attrs:
│       │   ├── channel
│       │   ├── name
│       │   ├── scale_factor
│       │   ├── source
│       │   └── units
│       ├── event_1
│       ├── event_5
│       ├── sample_freq
│       ├── samples_per_ts
│       ├── time
│       └── value
└── waveforms/
    └── art1 | art1fem1 | co2 | cvp2 | cvp3 | cvp5 | fem2 | fem3 | i | icp1 | icp2 | icp3 | icp4 | icp4la4 | ii | iii | rr | spo2 | v
        ├── attrs:
        │   ├── channel
        │   ├── name
        │   ├── scale_factor
        │   ├── source
        │   └── units
        ├── event_1
        ├── event_5
        ├── sample_freq
        ├── samples_per_ts
        ├── time
        └── value
```