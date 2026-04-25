import { labelDataContext } from '@Editor/Editor.jsx'
import { useContext } from 'react'
import styles from './Footer.module.scss'

export default function Footer() {
	const tg = window.Telegram ? window.Telegram.WebApp : null 
	const labelData = useContext(labelDataContext).labelData

	const payload = {
		topic: labelData.topic,
		extra_info: labelData.extra_info.map(item => item.value),
		barcode: labelData.barcode,
		styles: {
			fontSize: labelData.styles.fontSize,
			bold: labelData.styles.bold,
			align: labelData.styles.align,
			uppercase: labelData.styles.uppercase,
		},
	}

	const handleClick = () => {
		if (!tg) {
			console.warn('Только для telegram')
			return
		}
		tg.sendData(JSON.stringify(payload))
		tg.close()
	}

	return (
		<footer className={styles.Footer}>
			<button onClick={handleClick}>
				<h2>Сохранить и отправить</h2>
			</button>
		</footer>
	)
}
