// Стили
import styles from './TextEditor.module.scss'

import { labelDataContext } from '@Editor/Editor.jsx'
import { useContext, useEffect, useState } from 'react'

import Aa from '@assets/icons/Aa.svg'
import bold_icon from '@assets/icons/bold.svg'
import center from '@assets/icons/center.svg'
import left from '@assets/icons/left.svg'
import minus from '@assets/icons/minus.svg'
import plus from '@assets/icons/plus_light.svg'
import right from '@assets/icons/right.svg'

export default function TextEditor() {
	const setLabelData = useContext(labelDataContext).setLabelData

	const [size, setSize] = useState(13)
	useEffect(() => {
		setLabelData(prev => ({
			...prev,
			styles: {
				...prev.styles,
				fontSize: size,
			},
		}))
	}, [size])

	const [bold, setBold] = useState(false)
	useEffect(() => {
		setLabelData(prev => ({
			...prev,
			styles: {
				...prev.styles,
				bold: bold,
			},
		}))
	}, [bold])

	const [align, setAlign] = useState('left')
	useEffect(() => {
		setLabelData(prev => ({
			...prev,
			styles: {
				...prev.styles,
				align: align,
			},
		}))
	}, [align])

	const [uppercase, setUppercase] = useState(false)
	useEffect(() => {
		setLabelData(prev => ({
			...prev,
			styles: {
				...prev.styles,
				uppercase: uppercase,
			},
		}))
	}, [uppercase])

	const MAX_SIZE = 21
	const MIN_SIZE = 1
	const STEP = 3

	return (
		<div className={styles.TextEditor}>
			<div className={styles.textStyle}>
				<button
					onClick={() => {
						setBold(bold ? false : true)
					}}
				>
					<img src={bold_icon} alt='B' />
				</button>
				<div className={styles.textPosition}>
					<button
						onClick={() => {
							setAlign('left')
						}}
					>
						<img src={left} alt='' />
					</button>
					<button
						onClick={() => {
							setAlign('center')
						}}
					>
						<img src={center} alt='' />
					</button>
					<button
						onClick={() => {
							setAlign('right')
						}}
					>
						<img src={right} alt='' />
					</button>
				</div>
				<button
					onClick={() => {
						setUppercase(uppercase ? false : true)
					}}
				>
					<img src={Aa} alt='Aa' />
				</button>
			</div>

			<div className={styles.textSize}>
				<button
					onClick={() => {
						setSize(Math.max(size - STEP, MIN_SIZE))
					}}
				>
					<img src={minus} alt='-' />
				</button>
				<input
					type='range'
					min={MIN_SIZE}
					max={MAX_SIZE}
					value={size}
					id=''
					onChange={e => {
						setSize(+e.target.value)
					}}
				/>
				<button
					onClick={() => {
						setSize(Math.min(size + STEP, MAX_SIZE))
					}}
				>
					<img src={plus} alt='' />
				</button>
			</div>
		</div>
	)
}
