document.addEventListener('DOMContentLoaded', () => {
    const gridContainer = document.querySelector('.animation-grid');
    if (!gridContainer) return;

    // Configuration
    const gridDimension = 20;
    const tiltAngleMax = 45;
    const effectRadius = 3;
    const animEasing = 'power3.out';
    const animTiming = { in: 0.3, out: 0.6 };
    const cubeFaceColor = '#0d0015';
    const enableAutoAnim = true;
    const clickRipple = false;
    const rippleColorValue = '#fff';
    const rippleVelocity = 2;

    let isUserInteracting = false;
    let inactivityTimeout = null;
    let animFrame = null;
    let autoAnimFrame = null;
    const autoPosition = { x: Math.random() * gridDimension, y: Math.random() * gridDimension };
    const autoDestination = { x: Math.random() * gridDimension, y: Math.random() * gridDimension };

    // Build the cube grid
    function buildCubeGrid() {
        gridContainer.innerHTML = '';
        for (let rowIdx = 0; rowIdx < gridDimension; rowIdx++) {
            for (let colIdx = 0; colIdx < gridDimension; colIdx++) {
                const cubeElement = document.createElement('div');
                cubeElement.classList.add('grid-cube');
                cubeElement.dataset.row = rowIdx;
                cubeElement.dataset.col = colIdx;
                cubeElement.innerHTML = `
                    <div class="cube-side cube-side--top"></div>
                    <div class="cube-side cube-side--bottom"></div>
                    <div class="cube-side cube-side--left"></div>
                    <div class="cube-side cube-side--right"></div>
                    <div class="cube-side cube-side--front"></div>
                    <div class="cube-side cube-side--back"></div>
                `;
                gridContainer.appendChild(cubeElement);
            }
        }
    }

    // Apply tilt effect
    const applyTiltEffect = (centerRow, centerCol) => {
        gridContainer.querySelectorAll('.grid-cube').forEach(cube => {
            const cubeRow = +cube.dataset.row;
            const cubeCol = +cube.dataset.col;
            const distance = Math.hypot(cubeRow - centerRow, cubeCol - centerCol);

            if (distance <= effectRadius) {
                const intensity = 1 - distance / effectRadius;
                const tiltAngle = intensity * tiltAngleMax;
                gsap.to(cube, {
                    duration: animTiming.in,
                    ease: animEasing,
                    overwrite: true,
                    rotateX: -tiltAngle,
                    rotateY: tiltAngle
                });
            } else {
                gsap.to(cube, {
                    duration: animTiming.out,
                    ease: 'power3.out',
                    overwrite: true,
                    rotateX: 0,
                    rotateY: 0
                });
            }
        });
    };

    // Reset all cubes
    const resetAllCubes = () => {
        gridContainer.querySelectorAll('.grid-cube').forEach(cube =>
            gsap.to(cube, {
                duration: animTiming.out,
                rotateX: 0,
                rotateY: 0,
                ease: 'power3.out'
            })
        );
    };

    // Mouse movement handler
    const handlePointerMovement = (event) => {
        isUserInteracting = true;
        if (inactivityTimeout) clearTimeout(inactivityTimeout);

        const bounds = gridContainer.getBoundingClientRect();
        const cellWidth = bounds.width / gridDimension;
        const cellHeight = bounds.height / gridDimension;
        const targetCol = (event.clientX - bounds.left) / cellWidth;
        const targetRow = (event.clientY - bounds.top) / cellHeight;

        if (animFrame) cancelAnimationFrame(animFrame);
        animFrame = requestAnimationFrame(() => applyTiltEffect(targetRow, targetCol));

        inactivityTimeout = setTimeout(() => {
            isUserInteracting = false;
        }, 3000);
    };

    // Click ripple effect
    const handleClickRipple = (event) => {
        if (!clickRipple) return;
        const bounds = gridContainer.getBoundingClientRect();
        const cellWidth = bounds.width / gridDimension;
        const cellHeight = bounds.height / gridDimension;

        const clickX = event.clientX || (event.touches && event.touches[0].clientX);
        const clickY = event.clientY || (event.touches && event.touches[0].clientY);

        const hitCol = Math.floor((clickX - bounds.left) / cellWidth);
        const hitRow = Math.floor((clickY - bounds.top) / cellHeight);

        const ringDelayBase = 0.15;
        const animDurBase = 0.3;
        const holdDurBase = 0.6;

        const delayPerRing = ringDelayBase / rippleVelocity;
        const animDuration = animDurBase / rippleVelocity;
        const holdDuration = holdDurBase / rippleVelocity;

        const ringGroups = {};
        gridContainer.querySelectorAll('.grid-cube').forEach(cube => {
            const cubeRow = +cube.dataset.row;
            const cubeCol = +cube.dataset.col;
            const dist = Math.hypot(cubeRow - hitRow, cubeCol - hitCol);
            const ringNum = Math.round(dist);
            if (!ringGroups[ringNum]) ringGroups[ringNum] = [];
            ringGroups[ringNum].push(cube);
        });

        Object.keys(ringGroups)
            .map(Number)
            .sort((a, b) => a - b)
            .forEach(ringNum => {
                const ringDelay = ringNum * delayPerRing;
                const cubeFaces = ringGroups[ringNum].flatMap(cube => Array.from(cube.querySelectorAll('.cube-side')));

                gsap.to(cubeFaces, {
                    backgroundColor: rippleColorValue,
                    duration: animDuration,
                    delay: ringDelay,
                    ease: 'power3.out'
                });
                gsap.to(cubeFaces, {
                    backgroundColor: cubeFaceColor,
                    duration: animDuration,
                    delay: ringDelay + animDuration + holdDuration,
                    ease: 'power3.out'
                });
            });
    };

    // Automatic animation loop
    const runAutoAnimation = () => {
        if (!isUserInteracting) {
            const currentPos = autoPosition;
            const targetPos = autoDestination;
            const moveSpeed = 0.02;

            currentPos.x += (targetPos.x - currentPos.x) * moveSpeed;
            currentPos.y += (targetPos.y - currentPos.y) * moveSpeed;
            applyTiltEffect(currentPos.y, currentPos.x);

            if (Math.hypot(currentPos.x - targetPos.x, currentPos.y - targetPos.y) < 0.1) {
                autoDestination.x = Math.random() * gridDimension;
                autoDestination.y = Math.random() * gridDimension;
            }
        }
        autoAnimFrame = requestAnimationFrame(runAutoAnimation);
    };

    // Initialize everything
    buildCubeGrid();
    gridContainer.addEventListener('pointermove', handlePointerMovement);
    gridContainer.addEventListener('pointerleave', resetAllCubes);
    gridContainer.addEventListener('click', handleClickRipple);

    if (enableAutoAnim) {
        autoAnimFrame = requestAnimationFrame(runAutoAnimation);
    }
});
