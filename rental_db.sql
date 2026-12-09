--
-- PostgreSQL database dump
--

\restrict YQyjXx7T5b1PB27Pa34l6xwdELcYm1M4EaIgoaOF0TMp2Tt6C7L48u1PV4ZW1uy

-- Dumped from database version 17.10
-- Dumped by pg_dump version 17.10

-- Started on 2026-12-09 08:48:06

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 217 (class 1259 OID 17189)
-- Name: kendaraan; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.kendaraan (
    id_kendaraan integer NOT NULL,
    nama character varying(50) NOT NULL,
    jenis character varying(50) NOT NULL,
    tarif_per_hari numeric(12,0) NOT NULL
);


ALTER TABLE public.kendaraan OWNER TO postgres;

--
-- TOC entry 218 (class 1259 OID 17192)
-- Name: kendaraan_id_kendaraan_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.kendaraan_id_kendaraan_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.kendaraan_id_kendaraan_seq OWNER TO postgres;

--
-- TOC entry 4919 (class 0 OID 0)
-- Dependencies: 218
-- Name: kendaraan_id_kendaraan_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.kendaraan_id_kendaraan_seq OWNED BY public.kendaraan.id_kendaraan;


--
-- TOC entry 219 (class 1259 OID 17193)
-- Name: penyewa; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.penyewa (
    id_penyewa integer NOT NULL,
    nama character varying(50) NOT NULL,
    no_hp character varying(50) NOT NULL
);


ALTER TABLE public.penyewa OWNER TO postgres;

--
-- TOC entry 220 (class 1259 OID 17196)
-- Name: penyewa_id_penyewa_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.penyewa_id_penyewa_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.penyewa_id_penyewa_seq OWNER TO postgres;

--
-- TOC entry 4920 (class 0 OID 0)
-- Dependencies: 220
-- Name: penyewa_id_penyewa_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.penyewa_id_penyewa_seq OWNED BY public.penyewa.id_penyewa;


--
-- TOC entry 221 (class 1259 OID 17197)
-- Name: sewa; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.sewa (
    id_sewa integer NOT NULL,
    id_kendaraan integer NOT NULL,
    id_penyewa integer NOT NULL,
    tgl_sewa date NOT NULL,
    lama_hari integer NOT NULL,
    total_biaya numeric(12,0)
);


ALTER TABLE public.sewa OWNER TO postgres;

--
-- TOC entry 222 (class 1259 OID 17200)
-- Name: sewa_id_sewa_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.sewa_id_sewa_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.sewa_id_sewa_seq OWNER TO postgres;

--
-- TOC entry 4921 (class 0 OID 0)
-- Dependencies: 222
-- Name: sewa_id_sewa_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.sewa_id_sewa_seq OWNED BY public.sewa.id_sewa;


--
-- TOC entry 4752 (class 2604 OID 17201)
-- Name: kendaraan id_kendaraan; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.kendaraan ALTER COLUMN id_kendaraan SET DEFAULT nextval('public.kendaraan_id_kendaraan_seq'::regclass);


--
-- TOC entry 4753 (class 2604 OID 17202)
-- Name: penyewa id_penyewa; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.penyewa ALTER COLUMN id_penyewa SET DEFAULT nextval('public.penyewa_id_penyewa_seq'::regclass);


--
-- TOC entry 4754 (class 2604 OID 17203)
-- Name: sewa id_sewa; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.sewa ALTER COLUMN id_sewa SET DEFAULT nextval('public.sewa_id_sewa_seq'::regclass);


--
-- TOC entry 4908 (class 0 OID 17189)
-- Dependencies: 217
-- Data for Name: kendaraan; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.kendaraan (id_kendaraan, nama, jenis, tarif_per_hari) FROM stdin;
1	Vario 160	Motor	80000
2	Alphard	Mobil Mewah	900000
3	Suzuki	Motor	80000
4	BMW	Mobil Mewah	80000
5	CBR 150	Motor	100000
6	CHEVROLET	Mobil Mewah	100000
7	Satria FU	Motor	50000
\.


--
-- TOC entry 4910 (class 0 OID 17193)
-- Dependencies: 219
-- Data for Name: penyewa; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.penyewa (id_penyewa, nama, no_hp) FROM stdin;
2	Dhani Ahmad	081098765432
3	Ayu Nawiroh	085123456789
1	Fulan Bin Fulan	081234567890
4	Rizky Febrian	0987654321
\.


--
-- TOC entry 4912 (class 0 OID 17197)
-- Dependencies: 221
-- Data for Name: sewa; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.sewa (id_sewa, id_kendaraan, id_penyewa, tgl_sewa, lama_hari, total_biaya) FROM stdin;
1	1	1	2026-11-12	3	240000
2	2	1	2026-11-20	2	1900000
3	4	1	2026-12-10	10	900000
4	5	2	2026-12-03	2	200000
5	6	3	2026-12-02	1	200000
6	7	4	2026-12-02	1	50000
\.


--
-- TOC entry 4922 (class 0 OID 0)
-- Dependencies: 218
-- Name: kendaraan_id_kendaraan_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.kendaraan_id_kendaraan_seq', 7, true);


--
-- TOC entry 4923 (class 0 OID 0)
-- Dependencies: 220
-- Name: penyewa_id_penyewa_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.penyewa_id_penyewa_seq', 4, true);


--
-- TOC entry 4924 (class 0 OID 0)
-- Dependencies: 222
-- Name: sewa_id_sewa_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.sewa_id_sewa_seq', 6, true);


--
-- TOC entry 4756 (class 2606 OID 17205)
-- Name: kendaraan kendaraan_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.kendaraan
    ADD CONSTRAINT kendaraan_pkey PRIMARY KEY (id_kendaraan);


--
-- TOC entry 4758 (class 2606 OID 17207)
-- Name: penyewa penyewa_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.penyewa
    ADD CONSTRAINT penyewa_pkey PRIMARY KEY (id_penyewa);


--
-- TOC entry 4760 (class 2606 OID 17209)
-- Name: sewa sewa_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.sewa
    ADD CONSTRAINT sewa_pkey PRIMARY KEY (id_sewa);


--
-- TOC entry 4761 (class 2606 OID 17210)
-- Name: sewa sewa_id_kendaraan_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.sewa
    ADD CONSTRAINT sewa_id_kendaraan_fkey FOREIGN KEY (id_kendaraan) REFERENCES public.kendaraan(id_kendaraan);


--
-- TOC entry 4762 (class 2606 OID 17215)
-- Name: sewa sewa_id_penyewa_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.sewa
    ADD CONSTRAINT sewa_id_penyewa_fkey FOREIGN KEY (id_penyewa) REFERENCES public.penyewa(id_penyewa);


-- Completed on 2026-12-09 08:48:06

--
-- PostgreSQL database dump complete
--

\unrestrict YQyjXx7T5b1PB27Pa34l6xwdELcYm1M4EaIgoaOF0TMp2Tt6C7L48u1PV4ZW1uy

