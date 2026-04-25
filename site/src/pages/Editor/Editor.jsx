import Footer from './components/Footer/Footer.jsx'
import Header from './components/Header/Header.jsx'
import Main from './components/Main/Main.jsx'

import { createContext, useEffect, useState } from 'react'

export const labelDataContext = createContext(undefined)

export default function Editor() {

	useEffect(() => {
		const tg = window.Telegram ? window.Telegram.WebApp : null
		if (!tg) {
			console.warn('Только для telegram')
			return
		}
		tg.ready()
		tg.expand()
	}, [])


	
	const qs = new URLSearchParams(location.search)
	const topic = qs.get('topic')
	const barcode = qs.get('barcode')

	const [labelData, setLabelData] = useState({
		topic: topic,
		extra_info: [],
		barcode: barcode,
		styles: {
			fontSize: 13,
			bold: false,
			align: 'left',
			uppercase: false,
		},
	})
	return (
		<>
			<labelDataContext.Provider value={{ labelData, setLabelData }}>
				<Header />
				<Main />
				<Footer />
			</labelDataContext.Provider>
		</>
	)
}